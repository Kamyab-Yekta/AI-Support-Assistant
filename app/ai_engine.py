import openai
import time
import logging
from typing import Dict, List, Tuple
from .config import settings

logger = logging.getLogger(__name__)

class AISupportEngine:
    def __init__(self):
        self.client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
        
    async def process_support_request(self, query: str, context: Dict = None) -> Dict:
        """Main method to process support requests"""
        start_time = time.time()
        
        try:
            # Build intelligent prompt based on context
            messages = self._build_messages(query, context)
            
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=500,
                top_p=0.9
            )
            
            ai_response = response.choices[0].message.content
            response_time = time.time() - start_time
            tokens_used = response.usage.total_tokens
            
            # Analyze and enhance response
            enhanced_response = self._enhance_response(ai_response, query)
            confidence = self._calculate_confidence(enhanced_response)
            category = self._categorize_query(query)
            
            return {
                "response": enhanced_response,
                "response_time": round(response_time, 2),
                "tokens_used": tokens_used,
                "confidence": confidence,
                "category": category,
                "model_used": self.model,
                "suggested_actions": self._suggest_actions(enhanced_response)
            }
            
        except Exception as e:
            logger.error(f"AI processing error: {str(e)}")
            return self._get_fallback_response()
    
    def _build_messages(self, query: str, context: Dict) -> List[Dict]:
        """Build conversation messages for OpenAI"""
        system_message = {
            "role": "system",
            "content": f"""
            You are an expert AI customer support agent. Follow these rules:
            
            1. Be helpful, accurate, and professional
            2. Provide specific, actionable advice
            3. Ask clarifying questions when needed
            4. Escalate complex technical issues
            5. Admit when you don't know something
            6. Maintain appropriate brand voice
            
            Context: {context or 'No additional context'}
            """
        }
        
        user_message = {
            "role": "user", 
            "content": query
        }
        
        return [system_message, user_message]
    
    def _enhance_response(self, response: str, original_query: str) -> str:
        """Add professional formatting to AI response"""
        enhancements = [
            "💡 **Pro Tip**:",
            "🚀 **Next Steps**:", 
            "🔍 **Quick Check**:",
            "📞 **Need More Help?**:"
        ]
        
        # Simple enhancement - you can make this smarter
        if "step" in response.lower() or "follow" in response.lower():
            return response + f"\n\n{enhancements[1]} If you need further assistance, just ask!"
        
        return response + f"\n\n{enhancements[3]} Our team is here to help if you need more support."
    
    def _calculate_confidence(self, response: str) -> float:
        """Calculate confidence score for the response"""
        confidence_indicators = [
            len(response) > 100,           # Substantive response
            "?" not in response,           # Not asking questions
            "sorry" not in response.lower(), # Not apologizing
            "contact" not in response.lower(), # Not deflecting
            len(response.split()) > 20     # Detailed response
        ]
        
        score = sum(confidence_indicators) / len(confidence_indicators)
        return round(score, 2)
    
    def _categorize_query(self, query: str) -> str:
        """Simple query categorization"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['bill', 'payment', 'price', 'refund']):
            return "billing"
        elif any(word in query_lower for word in ['error', 'bug', 'technical', 'not working']):
            return "technical" 
        elif any(word in query_lower for word in ['how to', 'guide', 'tutorial']):
            return "how_to"
        else:
            return "general"
    
    def _suggest_actions(self, response: str) -> List[str]:
        """Extract suggested actions from response"""
        actions = []
        response_lower = response.lower()
        
        action_mapping = {
            "escalat": "escalate_to_human",
            "follow": "schedule_follow_up", 
            "check": "verify_information",
            "contact": "contact_customer",
            "update": "update_records"
        }
        
        for trigger, action in action_mapping.items():
            if trigger in response_lower:
                actions.append(action)
                
        return actions if actions else ["continue_conversation"]
    
    def _get_fallback_response(self) -> Dict:
        """Fallback when AI service fails"""
        return {
            "response": "I apologize, but I'm currently experiencing technical difficulties. Please try again in a few moments or contact our support team for immediate assistance.",
            "response_time": 0.1,
            "tokens_used": 0,
            "confidence": 0.3,
            "category": "system_error",
            "model_used": "fallback",
            "suggested_actions": ["retry_request", "contact_support"]
        }