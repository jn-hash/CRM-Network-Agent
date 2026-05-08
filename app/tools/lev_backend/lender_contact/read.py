from agno.tools.decorator import tool

from app.sferver_gql.get_lender_contact_by_email import GetLenderContactByEmailPersonByEmail
from app.sferver_gql.get_persons import GetPersonsPersonsEdgesNode
from app.sferver_gql.input_types import PersonFilter
from app.tools.base.base_tool import BaseTool


class LevBackendLenderContactReadTools(BaseTool):
    @tool
    async def get_lender_contact_by_email(self, email: str) -> GetLenderContactByEmailPersonByEmail | None:
        """
        Get a lender contact by their email.

        Args:
            email: The email of the lender contact to get.
        """
        return (await self.lev_backend_graphql_client.get_lender_contact_by_email(email=email)).personByEmail

    @tool
    async def query_lender_contacts(
        self, filters: PersonFilter
    ) -> list[GetPersonsPersonsEdgesNode]:
        """
        Query the user's lender contacts (people in their network).
        
        Search and filter lender contacts by name, company, email, location, or contact type.
        This returns contacts that belong to the current user's account.
        
        Args:
            filters: PersonFilter with options:
                - freeText: str | None - Free text search across name, email, company
                - orgId: int | None - Filter by organization/company ID
                - contactTypes: list[ContactTypeEnum] | None - Filter by contact type 
                  (options: "lender_contact", "sponsor", "broker", "equity_investor", 
                   "finance_broker", "investment_sales_broker", "legal", "generic")
                - states: list[str] | None - Filter by state (e.g., ["CA", "NY"])
                - myConnectedContactsOnly: bool | None - Only show user's own contacts
                - id: int | None - Specific contact ID
                - idIn: list[int] | None - List of contact IDs
                - and_: list[PersonFilter] | None - AND conditions
                - or_: list[PersonFilter] | None - OR conditions
        
        Returns:
            List of contacts with full details including:
            - Basic info: name, email, phone, title, company
            - Lender attributes: focus areas, responsiveness, contact preferences
            - Organization details
            - Last email exchange info
        """
        # Force myConnectedContactsOnly to True to scope to user's network
        filters.myConnectedContactsOnly = True
        
        result = await self.lev_backend_graphql_client.get_persons(
            filters=filters,
            first=100  # Default limit, can be adjusted
        )
        return result.persons
