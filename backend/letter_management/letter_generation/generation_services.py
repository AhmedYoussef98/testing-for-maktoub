from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from schima import LetterGenerationRequest, LetterGenerationResponse
from prompts_factory.instructions import instructions
from pathlib import Path
import json
from dotenv import load_dotenv
load_dotenv("E:/Maktoub/maktoub_project/.env")
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')))

class LetterGenerationService:
    """
    LangChain service for letter generation with 2 sequential chains:
    - Step 1: Draft Generation
    - Step 2: Refinement with category-specific instructions
    """

    def __init__(self):
        """
        Initialize the letter generation service.

        Args:
            api_key: OpenAI API key
            model_name: Model to use (default: gpt-4)
        """
        self.llm = ChatOpenAI(
            model_name="gpt-4.1",
            temperature=0.7
        )

        # Initialize output parser for structured JSON response
        self.output_parser = PydanticOutputParser(pydantic_object=LetterGenerationResponse)

        # Load prompt templates from files
        self.step1_prompt_template = self._load_prompt_template("system_step1.md")
        self.step2_prompt_template = self._load_prompt_template("system_step2.md")

        # Create the chains
        self.draft_chain = self._create_draft_chain()
        self.refinement_chain = self._create_refinement_chain()

    def _load_prompt_template(self, filename: str) -> str:
        """Load a prompt template from prompts_factory directory."""
        prompt_path = Path(__file__).parent / "prompts_factory" / filename

        if not prompt_path.exists():
            raise FileNotFoundError(f"System prompt file not found at: {prompt_path}")

        with open(prompt_path, 'r', encoding='utf-8') as f:
            return f.read()

    def _create_draft_chain(self):
        """
        Create the draft chain (Step 1) using system_step1.md
        Uses LCEL (LangChain Expression Language) syntax
        """
        # Create prompt template with variables
        prompt = PromptTemplate(
            template=self.step1_prompt_template,
            input_variables=[
                "user_prompt",
                "member_info",
                "recipient_name",
                "recipient_title",
                "format_instructions"
            ]
        )

        # Create the chain using LCEL: prompt | llm | output_parser
        chain = prompt | self.llm | self.output_parser

        return chain

    def _create_refinement_chain(self):
        """
        Create the refinement chain (Step 2) using system_step2.md
        This chain takes the draft output and refines it with category-specific instructions
        """
        # Create prompt template with variables
        prompt = PromptTemplate(
            template=self.step2_prompt_template,
            input_variables=[
                "letter_draft",
                "system_instructions",
                "client_instructions"
            ]
        )

        # Create the chain using LCEL: prompt | llm | output_parser
        chain = prompt | self.llm | self.output_parser

        return chain

    def _get_category_instructions(self, category: str, client_instructions: str = "") -> tuple:
        """
        Get general and category-specific instructions from instructions.py

        Args:
            category: The letter category (request, invitation, etc.)
            client_instructions: Optional client-specific instructions

        Returns:
            tuple: (system_instructions, final_client_instructions)
        """
        # Get general instructions
        general_instructions = instructions.get("general", "")

        # Get category-specific instructions
        category_instructions = instructions.get(category, "")

        # Combine general + category instructions
        system_instructions = f"{general_instructions}\n\n{category_instructions}"

        # Use client instructions if provided, otherwise empty
        final_client_instructions = client_instructions if client_instructions else ""

        return system_instructions, final_client_instructions

    def generate_draft_letter(
        self,
        request: LetterGenerationRequest,
        member_info: str = ""
    ) -> LetterGenerationResponse:
        """
        Generate a draft letter using Step 1 chain.

        Args:
            request: LetterGenerationRequest with user input
            member_info: Member/sender information

        Returns:
            LetterGenerationResponse in JSON format
        """

        # Prepare variables to fill the template
        input_vars = {
            "user_prompt": request.user_prompt,
            "member_info": member_info,
            "recipient_name": request.recpient_name,
            "recipient_title": request.recpient_job_title,
            "format_instructions": self.output_parser.get_format_instructions()
        }

        try:
            # Run the chain using LCEL invoke method
            # The chain automatically passes through: prompt -> llm -> output_parser
            parsed_result = self.draft_chain.invoke(input_vars)

            return parsed_result

        except Exception as e:
            raise Exception(f"Error generating draft letter: {str(e)}")

    def refine_letter(
        self,
        draft_response: LetterGenerationResponse,
        category: str,
        client_instructions: str = ""
    ) -> LetterGenerationResponse:
        """
        Refine the draft letter using Step 2 chain with category-specific instructions.

        Args:
            draft_response: The draft letter from step 1
            category: Letter category (request, invitation, etc.)
            client_instructions: Optional client-specific instructions

        Returns:
            LetterGenerationResponse: Refined letter in JSON format
        """
        # Get instructions based on category
        system_instructions, final_client_instructions = self._get_category_instructions(
            category, client_instructions
        )

        # Convert draft to JSON string
        draft_json = json.dumps(draft_response.model_dump(), ensure_ascii=False, indent=2)

        # Prepare input variables for step 2 chain
        input_vars = {
            "letter_draft": draft_json,
            "system_instructions": system_instructions,
            "client_instructions": final_client_instructions
        }

        try:
            # Run the refinement chain
            refined_result = self.refinement_chain.invoke(input_vars)

            return refined_result

        except Exception as e:
            raise Exception(f"Error refining letter: {str(e)}")

    def generate_letter(
        self,
        request: LetterGenerationRequest,
        member_info: str = "",
        client_instructions: str = ""
    ) -> dict:
        """
        Main method to generate letter through both sequential chains.
        Step 1: Generate draft
        Step 2: Refine with category-specific instructions

        Args:
            request: LetterGenerationRequest object
            member_info: Sender information
            client_instructions: Optional client-specific instructions

        Returns:
            dict: JSON formatted LetterGenerationResponse
        """

        # Step 1: Generate draft
        draft_response = self.generate_draft_letter(request, member_info)

        # Step 2: Refine with category instructions
        final_response = self.refine_letter(
            draft_response,
            request.category,
            client_instructions
        )

        # Return as JSON dict
        return final_response.model_dump()




