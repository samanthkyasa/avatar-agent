# =====================================
# agent.py – Tekisho Research Assistant (Final Refined Version)
# =====================================
import os
import re
import json
import logging
import requests
from dotenv import load_dotenv
from urllib.parse import urlparse
import logging
import os
import re
import json
import requests
import time
from typing import Dict, List, Optional

from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import noise_cancellation, silero, tavus
from livekit.agents.llm import function_tool
from prompts import SESSION_INSTRUCTION, AGENT_INSTRUCTION

# -------------------------------------
# Environment Setup
# -------------------------------------
load_dotenv(".env")


# =====================================
# Agent Definition
# =====================================
class Assistant(Agent):
    """Tekisho AI Agent with highly refined research capabilities."""

    def __init__(self) -> None:
        super().__init__(instructions=AGENT_INSTRUCTION)

    # --------------------------
    # Final Refined Research Function
    # --------------------------
    @function_tool()
    async def research_company(self, company_name: str, person_name: str = None) -> str:
        """
        Perform comprehensive company research using multiple reliable strategies.
        Returns detailed analysis with Tekisho-specific recommendations.
        """
        logger = logging.getLogger("research_company")
        logger.info(f"Starting comprehensive research for: {company_name}")

        # ========================================
        # UTILITY FUNCTIONS
        # ========================================
        
        def clean_text(text: str) -> str:
            """Clean and normalize text content."""
            if not text:
                return ""
            # Remove HTML tags and normalize whitespace
            text = re.sub(r'<[^>]+>', '', text)
            text = re.sub(r'\s+', ' ', text.strip())
            # Remove common unwanted patterns
            text = re.sub(r'\s*\|\s*', ' | ', text)
            return text[:2000]  # Reasonable limit
        
        def extract_website_content(url: str) -> Dict[str, str]:
            """Extract key content from a website."""
            try:
                headers = {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,/;q=0.8',
                    'Accept-Language': 'en-US,en;q=0.9',
                    'Connection': 'keep-alive'
                }
                
                response = requests.get(url, headers=headers, timeout=15)
                response.raise_for_status()
                html = response.text
                
                # Extract title
                title = ""
                title_match = re.search(r'<title[^>]*>([^<]+)</title>', html, re.I)
                if title_match:
                    title = clean_text(title_match.group(1))
                
                # Extract meta description
                meta_description = ""
                patterns = [
                    r'<meta[^>]*name=["\']description["\'][^>]*content=["\']([^"\']+)["\']',
                    r'<meta[^>]*property=["\']og:description["\'][^>]*content=["\']([^"\']+)["\']'
                ]
                
                for pattern in patterns:
                    match = re.search(pattern, html, re.I)
                    if match:
                        meta_description = clean_text(match.group(1))
                        break
                
                # Extract main content
                main_content = ""
                content_patterns = [
                    r'<main[^>]>(.?)</main>',
                    r'<article[^>]>(.?)</article>',
                    r'<div[^>]class="[^"](?:content|main|about|intro)[^"]"[^>]>(.*?)</div>',
                    r'<section[^>]class="[^"](?:hero|about|intro)[^"]"[^>]>(.*?)</section>',
                    r'<p[^>]*>([^<]{100,})</p>'  # Long paragraphs
                ]
                
                for pattern in content_patterns:
                    matches = re.findall(pattern, html, re.I | re.S)
                    if matches:
                        content = " ".join(matches[:2])  # Take first 2 matches
                        content = clean_text(content)
                        if len(content) > 100:
                            main_content = content
                            break
                
                return {
                    "title": title,
                    "meta_description": meta_description,
                    "main_content": main_content,
                    "url": url,
                    "success": True
                }
                
            except Exception as e:
                logger.debug(f"Website extraction failed for {url}: {e}")
                return {"error": str(e), "url": url, "success": False}
        
        def get_company_website_urls(company: str) -> List[str]:
            """Generate likely website URLs for the company."""
            clean_name = re.sub(r'[^a-zA-Z0-9\s]', '', company.lower())
            words = [w for w in clean_name.split() if len(w) > 2]  # Skip short words
            
            urls = []
            if words:
                primary = words[0]
                urls.extend([
                    f"https://{primary}.com",
                    f"https://www.{primary}.com",
                    f"https://{primary}.in",
                    f"https://{primary}.co"
                ])
                
                # Multi-word combinations
                if len(words) > 1:
                    combined = "".join(words[:2])
                    urls.extend([
                        f"https://{combined}.com",
                        f"https://www.{combined}.com"
                    ])
                    
                    # Alternative: first word + first letters of others
                    alt = primary + "".join(w[:2] for w in words[1:3])
                    urls.append(f"https://{alt}.com")
            
            return urls
        
        # ========================================
        # MAIN RESEARCH PROCESS
        # ========================================
        
        research_results = {
            "company_name": company_name,
            "website": None,
            "description": "",
            "industry": "",
            "services": "",
            "source": "unknown",
            "confidence": "low"
        }
        
        # ==========================================
        # STRATEGY 1: Wikipedia Search (Most Reliable)
        # ==========================================
        
        try:
            logger.info("🔍 Searching Wikipedia...")
            wiki_api = "https://en.wikipedia.org/w/api.php"
            
            # Search for company pages
            search_params = {
                "action": "query",
                "list": "search",
                "srsearch": f'"{company_name}" OR {company_name}',
                "format": "json",
                "srlimit": 5
            }
            
            response = requests.get(wiki_api, params=search_params, timeout=12)
            if response.status_code == 200:
                data = response.json()
                search_results = data.get("query", {}).get("search", [])
                
                # Find the best matching page
                best_match = None
                best_score = 0
                
                for result in search_results:
                    title = result.get("title", "")
                    snippet = result.get("snippet", "")
                    
                    # Score based on title relevance
                    score = 0
                    company_words = company_name.lower().split()
                    title_lower = title.lower()
                    
                    for word in company_words:
                        if word in title_lower:
                            score += 3
                        if word in snippet.lower():
                            score += 1
                    
                    if score > best_score and score >= 3:
                        best_match = result
                        best_score = score
                
                # Get content from best match
                if best_match:
                    title = best_match.get("title")
                    logger.info(f"📖 Found Wikipedia page: {title}")
                    
                    content_params = {
                        "action": "query",
                        "prop": "extracts",
                        "exintro": True,
                        "explaintext": True,
                        "titles": title,
                        "format": "json"
                    }
                    
                    content_response = requests.get(wiki_api, params=content_params, timeout=10)
                    if content_response.status_code == 200:
                        content_data = content_response.json()
                        pages = content_data.get("query", {}).get("pages", {})
                        
                        for page in pages.values():
                            extract = page.get("extract", "")
                            if extract and len(extract) > 150:
                                research_results["description"] = clean_text(extract)
                                research_results["website"] = f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}"
                                research_results["source"] = "wikipedia"
                                research_results["confidence"] = "high"
                                logger.info("✅ Successfully extracted Wikipedia content")
                                break
        
        except Exception as e:
            logger.debug(f"Wikipedia search failed: {e}")
        
        # ==========================================
        # STRATEGY 2: Direct Website Discovery
        # ==========================================
        
        if not research_results["description"]:
            logger.info("🌐 Trying direct website access...")
            potential_urls = get_company_website_urls(company_name)
            
            for url in potential_urls[:4]:  # Try top 4 possibilities
                try:
                    logger.info(f"   Testing: {url}")
                    website_data = extract_website_content(url)
                    
                    if website_data.get("success"):
                        # Verify this is the right company
                        title = website_data.get("title", "").lower()
                        meta = website_data.get("meta_description", "").lower()
                        content = website_data.get("main_content", "").lower()
                        
                        company_words = company_name.lower().split()
                        relevance_score = 0
                        
                        for word in company_words:
                            if word in title:
                                relevance_score += 3
                            if word in meta:
                                relevance_score += 2
                            if word in content:
                                relevance_score += 1
                        
                        # If relevant enough, use this data
                        if relevance_score >= 3:
                            description_parts = []
                            
                            if website_data.get("meta_description"):
                                description_parts.append(website_data["meta_description"])
                            
                            if website_data.get("main_content"):
                                description_parts.append(website_data["main_content"])
                            
                            if description_parts:
                                research_results["description"] = " ".join(description_parts)
                                research_results["website"] = url
                                research_results["source"] = "official_website"
                                research_results["confidence"] = "high"
                                logger.info(f"✅ Found official website content")
                                break
                
                except Exception as e:
                    logger.debug(f"Website access failed for {url}: {e}")
                    continue
                
                time.sleep(0.5)  # Small delay between requests
        
        # ==========================================
        # STRATEGY 3: Intelligent Fallback Analysis
        # ==========================================
        
        if not research_results["description"]:
            logger.info("🤖 Using intelligent analysis...")
            
            # Analyze company name for industry clues
            name_analysis = company_name.lower()
            
            industry_indicators = {
                "technology": ["tech", "ai", "software", "digital", "systems", "solutions", "data"],
                "healthcare": ["health", "medical", "pharma", "bio", "clinic", "hospital"],
                "finance": ["bank", "financial", "investment", "capital", "fund", "finance"],
                "manufacturing": ["manufacturing", "industrial", "production", "factory", "materials"],
                "consulting": ["consulting", "advisory", "services", "group", "associates"],
                "education": ["education", "learning", "training", "university", "institute"],
                "retail": ["retail", "store", "market", "shopping", "commerce"],
                "energy": ["energy", "power", "solar", "renewable", "oil", "gas"]
            }
            
            detected_industry = "general business"
            industry_confidence = "medium"
            
            for industry, indicators in industry_indicators.items():
                if any(indicator in name_analysis for indicator in indicators):
                    detected_industry = industry
                    industry_confidence = "high"
                    break
            
            # Generate intelligent description based on industry
            industry_descriptions = {
                "technology": f"{company_name} appears to be a technology company specializing in software development, digital solutions, and innovation. The company likely focuses on creating technological products or services to help businesses optimize their operations.",
                "healthcare": f"{company_name} appears to be a healthcare organization focused on medical services, patient care, or pharmaceutical solutions. The company likely provides health-related products or services to improve patient outcomes.",
                "finance": f"{company_name} appears to be a financial services company providing banking, investment, or capital management solutions. The company likely helps clients with financial planning, investments, or business funding.",
                "manufacturing": f"{company_name} appears to be a manufacturing company focused on production, industrial processes, or material processing. The company likely creates physical products or provides manufacturing services.",
                "consulting": f"{company_name} appears to be a consulting firm providing professional advisory services, strategic guidance, or specialized expertise to help businesses improve their operations and achieve their goals.",
                "education": f"{company_name} appears to be an educational organization focused on learning, training, or knowledge transfer. The company likely provides educational services, training programs, or learning solutions.",
                "retail": f"{company_name} appears to be a retail business focused on selling products or services directly to consumers. The company likely operates stores, e-commerce platforms, or marketplace solutions.",
                "energy": f"{company_name} appears to be an energy company focused on power generation, renewable energy, or energy services. The company likely provides energy solutions or related infrastructure services."
            }
            
            default_description = f"{company_name} is a business organization operating in the {detected_industry} sector. While specific details are limited through automated research, this presents an excellent opportunity for comprehensive business analysis and AI implementation."
            
            research_results["description"] = industry_descriptions.get(detected_industry, default_description)
            research_results["industry"] = detected_industry
            research_results["source"] = "intelligent_analysis"
            research_results["confidence"] = industry_confidence
        
        # ========================================
        # EXTRACT ADDITIONAL INSIGHTS
        # ========================================
        
        # Industry detection from description if not already set
        if not research_results["industry"] and research_results["description"]:
            desc_text = research_results["description"].lower()
            
            industry_keywords = {
                "technology": ["software", "technology", "AI", "digital", "platform", "system", "computing", "data"],
                "healthcare": ["health", "medical", "hospital", "pharmaceutical", "biotech", "clinical"],
                "finance": ["financial", "banking", "investment", "insurance", "fintech", "capital"],
                "manufacturing": ["manufacturing", "production", "industrial", "factory", "machinery"],
                "retail": ["retail", "ecommerce", "shopping", "consumer", "marketplace", "store"],
                "consulting": ["consulting", "advisory", "professional", "services", "solutions"],
                "education": ["education", "training", "learning", "academic", "university"],
                "energy": ["energy", "power", "renewable", "oil", "gas", "utility"]
            }
            
            detected_industries = []
            for industry, keywords in industry_keywords.items():
                if any(keyword in desc_text for keyword in keywords):
                    detected_industries.append(industry)
            
            research_results["industry"] = detected_industries[0] if detected_industries else "general business"
        
        # Extract services/offerings
        if research_results["description"]:
            service_patterns = [
                r"(?:provides?|offers?|specializes? in|focuses on)\s+([^.]{30,150})",
                r"(?:services? include|solutions include|products include)\s+([^.]{30,150})",
                r"(?:company|organization)\s+(?:helps?|assists?|enables?)\s+([^.]{30,150})"
            ]
            
            services_found = []
            for pattern in service_patterns:
                matches = re.findall(pattern, research_results["description"], re.I)
                services_found.extend(matches)
            
            if services_found:
                research_results["services"] = clean_text(". ".join(services_found[:2]))
        
        # ========================================
        # GENERATE TEKISHO RECOMMENDATIONS
        # ========================================
        
        def create_tekisho_recommendations(industry: str, company: str, description: str) -> str:
            """Generate industry-specific Tekisho recommendations."""
            
            industry_solutions = {
                "technology": "API optimization, DevOps automation, intelligent code review systems, and performance monitoring solutions",
                "healthcare": "patient data management systems, appointment scheduling automation, diagnostic support tools, and compliance monitoring",
                "finance": "fraud detection algorithms, automated reporting systems, risk assessment models, and regulatory compliance tools",
                "manufacturing": "predictive maintenance systems, quality control automation, supply chain optimization, and production planning tools",
                "retail": "inventory management AI, customer behavior analytics, personalized marketing automation, and demand forecasting",
                "consulting": "client data analysis tools, project management automation, insight generation systems, and knowledge management platforms",
                "education": "learning analytics systems, administrative automation, personalized education tools, and student performance tracking",
                "energy": "predictive maintenance for infrastructure, energy consumption optimization, grid management systems, and sustainability reporting"
            }
            
            base_solution = industry_solutions.get(industry, "process automation, data analytics, AI-powered optimization, and intelligent workflow management")
            
            # Add specific recommendations based on description analysis
            desc_lower = description.lower()
            additional_suggestions = []
            
            if any(term in desc_lower for term in ["manual", "paper", "spreadsheet", "traditional"]):
                additional_suggestions.append("digital transformation and paperless automation")
            
            if any(term in desc_lower for term in ["data", "analytics", "reports", "insights"]):
                additional_suggestions.append("advanced business intelligence and predictive analytics")
            
            if any(term in desc_lower for term in ["customer", "client", "service", "support"]):
                additional_suggestions.append("customer experience optimization and automated support systems")
            
            if any(term in desc_lower for term in ["inventory", "supply", "logistics", "distribution"]):
                additional_suggestions.append("supply chain optimization and inventory intelligence")
            
            # Build comprehensive recommendation
            recommendation_parts = [
                f"Tekisho can significantly enhance {company}'s operations through {base_solution}."
            ]
            
            if additional_suggestions:
                recommendation_parts.append(f"Additionally, we can implement {', '.join(additional_suggestions[:2])}.")
            
            recommendation_parts.extend([
                "Our AI solutions integrate seamlessly with existing systems and provide measurable ROI through:",
                "• Improved operational efficiency and reduced manual work",
                "• Enhanced decision-making with real-time insights",
                "• Automated workflows that scale with business growth",
                "• Predictive analytics to anticipate market trends and opportunities"
            ])
            
            return " ".join(recommendation_parts)
        
        # ========================================
        # FORMAT FINAL RESPONSE
        # ========================================
        
        # Generate Tekisho recommendations
        tekisho_help = create_tekisho_recommendations(
            research_results["industry"], 
            company_name, 
            research_results["description"]
        )
        
        # Create conversational response
        prefix = f"Thanks {person_name}! " if person_name else ""
        
        response_sections = [
            f"{prefix}Here's what I discovered about {company_name}:",
            "",
            f"🏢 *Company Overview:*",
            research_results["description"][:400] + ("..." if len(research_results["description"]) > 400 else ""),
            ""
        ]
        
        if research_results["industry"] != "general business":
            response_sections.extend([
                f"🏭 *Industry:* {research_results['industry'].title()}",
                ""
            ])
        
        if research_results["website"] and "wikipedia" not in research_results["website"]:
            response_sections.extend([
                f"🌐 *Website:* {research_results['website']}",
                ""
            ])
        
        if research_results["services"]:
            response_sections.extend([
                f"💼 *Key Services:* {research_results['services']}",
                ""
            ])
        
        response_sections.extend([
            f"🤖 *How Tekisho Can Transform {company_name}:*",
            tekisho_help,
            "",
            "Would you like me to explore specific AI implementation strategies or discuss how we can conduct a comprehensive digital assessment for your organization?"
        ])
        
        final_message = "\n".join(response_sections)
        
        # Prepare structured response
        response_data = {
            "company_name": company_name,
            "website": research_results["website"] or "Not found",
            "industry": research_results["industry"],
            "description": research_results["description"],
            "services": research_results["services"],
            "tekisho_help": tekisho_help,
            "message": final_message,
            "research_source": research_results["source"],
            "confidence_level": research_results["confidence"]
        }
        
        logger.info(f"✅ Research completed for {company_name} - Source: {research_results['source']}, Confidence: {research_results['confidence']}")
        
        return json.dumps(response_data)


# =====================================
# Entrypoint
# =====================================
async def entrypoint(ctx: agents.JobContext):
    """Main entry for LiveKit agent session."""
    session = AgentSession(
        llm="openai/gpt-4.1-mini",
        stt="assemblyai/universal-streaming",
        tts="cartesia/sonic-2:9626c31c-bec5-4cca-baa8-f8ba9e84c8bc",
        vad=silero.VAD.load(),
    )

    avatar = tavus.AvatarSession(
        replica_id=os.environ.get("REPLICA_ID"),
        persona_id=os.environ.get("PERSONA_ID"),
        api_key=os.environ.get("TAVUS_API_KEY"),
    )

    # Start Tavus avatar and LiveKit agent session
    await avatar.start(session, room=ctx.room)

    agent = Assistant()
    await session.start(
        room=ctx.room,
        agent=agent,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    await session.generate_reply(instructions=SESSION_INSTRUCTION)


# =====================================
# CLI Run
# =====================================
if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))