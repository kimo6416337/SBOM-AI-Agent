import hashlib
import json
import os
import subprocess
from pathlib import Path
from tavily import TavilyClient

get_weather_info_function = {
    "name": "get_weather_info",
    "description": "Retrieves the current weather information for a specified location.",
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "The location for which to retrieve weather information.",
            },
        },
        "required": ["location"]
    }
}

get_current_date_and_time_function = {
    "name": "get_current_date_and_time",
    "description": "Retrieves the current local date and time in location.",
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "The location for which to retrieve the current date and time.",
            },
        },
        "required": ["location"]
    }
}

tavily_search_function = {
    "name": "tavily_search",
    "description": "Performs a web search using Tavily API to find relevant information on the internet based on a query.",
    "parameters": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The search query to find information on the web.",
            },
        },
        "required": ["query"]
    }
}

tavily_extract_function = {
    "name": "tavily_extract",
    "description": "Extracts and parses content from one or more URLs using Tavily API. Returns clean, structured content from web pages.",
    "parameters": {
        "type": "object",
        "properties": {
            "urls": {
                "type": "array",
                "items": {
                    "type": "string"
                },
                "description": "List of URLs to extract content from.",
            },
        },
        "required": ["urls"]
    }
}

check_sbom_function = {
    "name": "check_sbom",
    "description": "Validates an SBOM (Software Bill of Materials) file using sbomify.exe. Checks if the SBOM file complies with standards and guidelines.",
    "parameters": {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "The file path to the SBOM file to be validated (e.g., 'sbom.json', './files/sbom.xml')",
            },
        },
        "required": ["path"]
    }
}

command_execute_function = {
    "name": "execute_command",
    "description": "Executes a shell command and returns the output, including stdout, stderr, and exit code.",
    "parameters": {
        "type": "object",
        "properties": {
            "cmd": {
                "type": "string",
                "description": "The shell command to execute.",
            },
        },
        "required": ["cmd"]
    }
}

read_file_content_function = {
    "name": "read_file_content",
    "description": "Reads the content of a file given the directory path and file name. Directory path defaults to current directory.",
    "parameters": {
        "type": "object",
        "properties": {
            "directory_path": {
                "type": "string",
                "description": "The directory path where the file is located. Defaults to current directory if not provided.",
                "default": "."
            },
            "file_name": {
                "type": "string",
                "description": "The name of the file to read.",
            },
        },
        "required": ["file_name"]
    }
}

create_file_function = {
    "name": "create_file",
    "description": "Creates a new file in the specified directory with the given file name. Directory path defaults to current directory.",
    "parameters": {
        "type": "object",
        "properties": {
            "directory_path": {
                "type": "string",
                "description": "The directory path where to create the file. Defaults to current directory if not provided.",
                "default": "."
            },
            "file_name": {
                "type": "string",
                "description": "The name of the file to create.",
            },
        },
        "required": ["file_name"]
    }
}

write_file_function = {
    "name": "write_file",
    "description": "Writes content to a file, overwriting the entire file content. File path can be relative or absolute.",
    "parameters": {
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "The relative or absolute path of the file to write to.",
            },
            "content": {
                "type": "string",
                "description": "The content to write to the file.",
            },
        },
        "required": ["file_path", "content"]
    }
}

search_package_info_function = {
    "name": "search_package_info",
    "description": "Searches for package information (supplier and license) from package registries based on the programming language. Supports JavaScript (npm), Java (Maven Central, MVN Repository), C#/.NET (NuGet), Python (PyPI), Go (pkg.go.dev), and global search (GitHub).",
    "parameters": {
        "type": "object",
        "properties": {
            "program_type": {
                "type": "string",
                "enum": ["javascript", "java", "csharp", "dotnet", "python", "golang", "go", "global"],
                "description": "The programming language type. Use 'javascript' for npm packages, 'java' for Maven packages, 'csharp' or 'dotnet' for NuGet packages, 'python' for PyPI packages, 'golang' or 'go' for Go packages, 'global' for GitHub repository search.",
            },
            "query_string": {
                "type": "string",
                "description": "The package name or keyword to search for.",
            },
        },
        "required": ["program_type", "query_string"]
    }
}

calculate_sha256_function = {
    "name": "calculate_sha256",
    "description": "Calculates the SHA256 checksum of a specified file.",
    "parameters": {
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "The path to the file for which to calculate the SHA256 checksum.",
            },
        },
        "required": ["file_path"]
    }
}

def get_weather_info(location: str) -> str:
    # Dummy implementation for weather info retrieval
    return json.dumps({"location": location, "temperature": "27°C", "temperature_unit": "Celsius", "condition": "Sunny"})

def get_current_date_and_time(location: str) -> str:
    from datetime import datetime
    return json.dumps({"location": location, "date_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")})

def tavily_search(query: str) -> str:
    """
    Performs a web search using Tavily API.

    Args:
        query: The search query string

    Returns:
        JSON string containing search results
    """
    try:
        tavily_api_key = os.getenv("TAVILY_API_KEY")
        if not tavily_api_key:
            return json.dumps({"error": "TAVILY_API_KEY not found in environment variables"})

        client = TavilyClient(api_key=tavily_api_key)
        response = client.search(query=query)
        return json.dumps(response)
    except Exception as e:
        return json.dumps({"error": str(e)})

def tavily_extract(urls: list) -> str:
    """
    Extracts content from one or more URLs using Tavily API.

    Args:
        urls: List of URLs to extract content from

    Returns:
        JSON string containing extracted content from all URLs
    """
    try:
        tavily_api_key = os.getenv("TAVILY_API_KEY")
        if not tavily_api_key:
            return json.dumps({"error": "TAVILY_API_KEY not found in environment variables"})

        # Ensure urls is a list
        if isinstance(urls, str):
            urls = [urls]

        client = TavilyClient(api_key=tavily_api_key)
        response = client.extract(urls=urls)
        return json.dumps(response)
    except Exception as e:
        return json.dumps({"error": str(e)})

def check_sbom(path: str) -> str:
    """
    Validates an SBOM file using sbomify.exe.

    Args:
        path: Path to the SBOM file to validate

    Returns:
        JSON string containing validation results
    """
    try:
        # Get the directory where this script is located
        script_dir = Path(__file__).parent
        sbomify_path = script_dir / "sbomify.exe"

        # Check if sbomify.exe exists
        if not sbomify_path.exists():
            return json.dumps({
                "error": f"sbomify.exe not found at {sbomify_path}",
                "status": "failed"
            })

        # Check if the SBOM file exists
        sbom_file = Path(path)
        if not sbom_file.exists():
            return json.dumps({
                "error": f"SBOM file not found at {path}",
                "status": "failed"
            })

        # Run sbomify.exe chkbom -path <sbom_file>
        result = subprocess.run(
            [str(sbomify_path), "chkbom", "-path", str(sbom_file)],
            capture_output=True,
            text=True,
            timeout=30
        )

        # Parse the output
        output = {
            "command": f"sbomify.exe chkbom -path {path}",
            "exit_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "status": "passed" if result.returncode == 0 else "failed"
        }

        return json.dumps(output)

    except subprocess.TimeoutExpired:
        return json.dumps({
            "error": "SBOM validation timed out (exceeded 30 seconds)",
            "status": "failed"
        })
    except Exception as e:
        return json.dumps({
            "error": str(e),
            "status": "failed"
        })

def execute_command(cmd: str) -> str:
    """
    Executes a shell command and returns the output.

    Args:
        cmd: The shell command to execute

    Returns:
        JSON string containing command execution results
    """
    try:
        # Run the command with shell=True for Windows compatibility
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )

        # Parse the output
        output = {
            "command": cmd,
            "exit_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "status": "success" if result.returncode == 0 else "failed"
        }

        return json.dumps(output, ensure_ascii=False)

    except subprocess.TimeoutExpired:
        return json.dumps({
            "error": "Command execution timed out (exceeded 30 seconds)",
            "command": cmd,
            "status": "failed"
        }, ensure_ascii=False)
    except Exception as e:
        return json.dumps({
            "error": str(e),
            "command": cmd,
            "status": "failed"
        }, ensure_ascii=False)

def read_file_content(directory_path: str = ".", file_name: str = None) -> str:
    """
    Reads the content of a file.

    Args:
        directory_path: The directory path where the file is located (default: current directory)
        file_name: The name of the file to read

    Returns:
        JSON string containing file content or error
    """
    try:
        if not file_name:
            return json.dumps({
                "error": "File name is required",
                "status": "failed"
            }, ensure_ascii=False)

        file_path = Path(directory_path) / file_name
        if not file_path.exists():
            return json.dumps({
                "error": f"File not found: {file_path}",
                "status": "failed"
            }, ensure_ascii=False)

        if not file_path.is_file():
            return json.dumps({
                "error": f"Path is not a file: {file_path}",
                "status": "failed"
            }, ensure_ascii=False)

        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        return json.dumps({
            "file_path": str(file_path),
            "content": content,
            "status": "success"
        }, ensure_ascii=False)

    except UnicodeDecodeError:
        return json.dumps({
            "error": "File contains non-text content or encoding error",
            "file_path": str(file_path),
            "status": "failed"
        }, ensure_ascii=False)
    except Exception as e:
        return json.dumps({
            "error": str(e),
            "status": "failed"
        }, ensure_ascii=False)

def create_file(directory_path: str = ".", file_name: str = None) -> str:
    """
    Creates a new empty file.

    Args:
        directory_path: The directory path where to create the file (default: current directory)
        file_name: The name of the file to create

    Returns:
        JSON string containing creation result
    """
    try:
        if not file_name:
            return json.dumps({
                "error": "File name is required",
                "status": "failed"
            }, ensure_ascii=False)

        dir_path = Path(directory_path)
        dir_path.mkdir(parents=True, exist_ok=True)  # Create directory if it doesn't exist

        file_path = dir_path / file_name

        if file_path.exists():
            return json.dumps({
                "error": f"File already exists: {file_path}",
                "status": "failed"
            }, ensure_ascii=False)

        # Create empty file
        file_path.touch()

        return json.dumps({
            "file_path": str(file_path),
            "status": "success",
            "message": "File created successfully"
        }, ensure_ascii=False)

    except Exception as e:
        return json.dumps({
            "error": str(e),
            "status": "failed"
        }, ensure_ascii=False)

def write_file(file_path: str, content: str) -> str:
    """
    Writes content to a file, overwriting the entire file.

    Args:
        file_path: The relative or absolute path of the file to write to
        content: The content to write to the file

    Returns:
        JSON string containing write result
    """
    try:
        if not file_path:
            return json.dumps({
                "error": "File path is required",
                "status": "failed"
            }, ensure_ascii=False)

        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)  # Create directory if it doesn't exist

        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)

        return json.dumps({
            "file_path": str(path),
            "status": "success",
            "message": "File written successfully",
            "content_length": len(content)
        }, ensure_ascii=False)

    except Exception as e:
        return json.dumps({
            "error": str(e),
            "status": "failed"
        }, ensure_ascii=False)


def search_package_info(program_type: str, query_string: str) -> str:
    """
    Searches for package information (supplier and license) from package registries.

    Args:
        program_type: The programming language type (javascript, java, csharp, dotnet, python, golang, go, global)
        query_string: The package name or keyword to search for

    Returns:
        JSON string containing package information including supplier and license
    """
    try:
        # Validate program_type
        valid_types = ["javascript", "java", "csharp", "dotnet", "python", "golang", "go", "global"]
        program_type = program_type.lower().strip()
        if program_type not in valid_types:
            return json.dumps({
                "error": f"Invalid program_type: {program_type}. Must be one of: {', '.join(valid_types)}",
                "status": "failed"
            }, ensure_ascii=False)

        # Build search query based on program type
        if program_type == "javascript":
            search_query = f'"{query_string}" npm package author license site:npmjs.com'
            registry = "npm (npmjs.com)"
        elif program_type == "java":
            search_query = f'"{query_string}" maven artifact license site:mvnrepository.com'
            registry = "Maven Central / MVN Repository"
        elif program_type in ["csharp", "dotnet"]:
            search_query = f'"{query_string}" nuget package author license site:nuget.org'
            registry = "NuGet"
        elif program_type == "python":
            search_query = f'"{query_string}" python package author license site:pypi.org'
            registry = "PyPI (pypi.org)"
        elif program_type in ["golang", "go"]:
            search_query = f'"{query_string}" go package license site:pkg.go.dev'
            registry = "Go Packages (pkg.go.dev)"
        elif program_type == "global":
            search_query = f'"{query_string}" github repository license'
            registry = "GitHub"

        # Use tavily_search to get package information
        tavily_api_key = os.getenv("TAVILY_API_KEY")
        if not tavily_api_key:
            return json.dumps({
                "error": "TAVILY_API_KEY not found in environment variables",
                "status": "failed"
            }, ensure_ascii=False)

        client = TavilyClient(api_key=tavily_api_key)
        
        # Search for package information
        try:
            response = client.search(query=search_query, max_results=5, include_answer=True)
            
            return json.dumps({
                "program_type": program_type,
                "query_string": query_string,
                "registry": registry,
                "search_query": search_query,
                "results": response,
                "status": "success",
                "note": "Please analyze the search results to find supplier (author/organization) and license information for the package."
            }, ensure_ascii=False)
            
        except Exception as e:
            return json.dumps({
                "error": str(e),
                "program_type": program_type,
                "query_string": query_string,
                "status": "failed"
            }, ensure_ascii=False)

    except Exception as e:
        return json.dumps({
            "error": str(e),
            "status": "failed"
        }, ensure_ascii=False)


def calculate_sha256(file_path: str) -> str:
    """
    Calculates the SHA256 checksum of a specified file.

    Args:
        file_path: The path to the file for which to calculate the SHA256 checksum

    Returns:
        The lowercase SHA256 checksum string of the file
    """
    try:
        path = Path(file_path)
        
        if not path.exists():
            return json.dumps({
                "error": f"File not found: {file_path}",
                "status": "failed"
            }, ensure_ascii=False)
        
        if not path.is_file():
            return json.dumps({
                "error": f"Path is not a file: {file_path}",
                "status": "failed"
            }, ensure_ascii=False)
        
        sha256_hash = hashlib.sha256()
        
        # Read file in chunks to handle large files efficiently
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                sha256_hash.update(chunk)
        
        checksum = sha256_hash.hexdigest().lower()
        
        return json.dumps({
            "file_path": str(path),
            "sha256": checksum,
            "status": "success"
        }, ensure_ascii=False)
        
    except Exception as e:
        return json.dumps({
            "error": str(e),
            "status": "failed"
        }, ensure_ascii=False)