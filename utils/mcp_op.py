from fastmcp import FastMCP
from models import SchemaModels
from neomodel import get_config, db
from dotenv import load_dotenv
import os
from neomodel.exceptions import NotConnected, ConstraintValidationFailed  # noqa

load_dotenv()

mcp = FastMCP("My Server App")

try:
    config = get_config()
    config.database_url = os.getenv("CONN_URL")
except NotConnected as e:
    raise e
except Exception as e:
    raise e


@mcp.tool
def get_schema(id: SchemaModels):
    if id.schema:
        results, meta = db.cypher_query("CALL db.schema.visualization()")
        return results, meta
    else:
        return "Required parameters are not sent"


if __name__ == "__main__":
    mcp.run("http", port=8001)
