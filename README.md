# Python - ServiceNow REST API Integration

## Purpose

Trying to integrate a ServiceNow (SNOW) instance with other programming languages, such as Python.

This is a very simple implementation using **ServiceNow REST APIs** to retrieve incident field values based on an incident's `sys_id`.

## Requirements & Dependencies

- **Python:** v3.13
- **Packages:**
  - `python-dotenv` – Load environment variables from a `.env` file.
  - `requests` – Handle HTTP requests to ServiceNow REST APIs.

## Getting Started

### 1. Create an Integration User

Create a dedicated integration user in your ServiceNow instance.

#### User Configuration

1. Create a new user with a username and password.
2. Enable **Web service access only** by setting **Identity type** to `Machine`.
3. Add the user to the `MFA Exempt User` group.
4. Assign the following roles:
   - `itil`
   - `snc_platform_rest_api_access`

> **Note:** Store the integration user's credentials securely. Avoid committing credentials or `.env` files to version control.

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
BASE_SNOW_URL=https://your-instance.service-now.com
INTEGRATE_USER_ID=your_integration_username
INTEGRATE_USER_PWD=your_integration_password
```

Replace the placeholder values with your ServiceNow instance URL and integration user credentials.

> **Note:** This implementation currently uses a username and password for authentication. In the future, authentication could be upgraded to **OAuth 2.0 / SSO**, allowing users to authenticate using their own accounts without having to manually manage or remember their ServiceNow credentials.

### 3. Install Dependencies

Install the required Python packages:

```bash
pip install requests python-dotenv
```

### 4. Run the Application

Run the main Python script:

```bash
# Run directly
python main.py

# OR run as a module
python -m src.main
```

## References

### Integration User

- [Create a User](https://www.servicenow.com/docs/r/platform-administration/user-administration/t_CreateAUser.html)
- [Base System Roles](https://www.servicenow.com/docs/r/xanadu/platform-administration/user-administration/r_BaseSystemRoles.html?contentId=ir9HNbqrMTSqG1IVSINkOA)
- [Create an Integration User](https://www.servicenow.com/docs/r/zurich/impact/task-create-integration-user.html)
- [Mark Service Accounts as Internal Integration Users](https://www.servicenow.com/docs/r/api-reference/web-services/t_MarkSvcAcctsAsInternalIntegUsers.html)

### ServiceNow REST APIs

- [REST API Explorer](https://www.servicenow.com/docs/r/api-reference/rest-api-explorer/use-REST-API-Explorer.html)

  Used to build and test API requests and inspect their responses before implementing them in the application.

- [ServiceNow REST API Collection](https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html)

  Reference for the available ServiceNow REST APIs, including the Table API used in this project.

## What's Next

- **Explore Scripted REST APIs:** Research ServiceNow Scripted REST APIs to build more dynamic and customized endpoints. For example:
  - Retrieve incidents by incident number.
  - Retrieve incidents within a specified creation date range.

  Reference: [ServiceNow Scripted REST APIs](https://www.servicenow.com/docs/r/api-reference/rest-api-explorer/c_CustomWebServices.html)

- **Build a Simple MCP Server:** Extend this project by building a basic Model Context Protocol (MCP) server that exposes ServiceNow API requests as tools. This will allow LLMs (Large Language Models) to interact with the ServiceNow instance by invoking these tools.

---

## Notes

This project is intended for learning and experimentation with ServiceNow REST API integration
