import requests
import urllib3
import logging
import src.config

logger = logging.getLogger(__name__)
logging.basicConfig(filename=src.config.LOG_FILE, level=logging.INFO, format=src.config.LOG_FORMAT)

#Disable InsecureRequestWarnings: https://urllib3.readthedocs.io/en/latest/advanced-usage.html#tls-warnings
urllib3.disable_warnings()


def get_method_source_api(endpoint_url:str) -> requests.Response:
    '''
    Blanket method to perform an API GET Method with the Centreon API Authentication token inserted in the headers for the source platform
    Parameters:
    endpoint URL
    Returns '''
    headers: dict = {
    'Accept': 'application/json',
    'Cache-Control':'no-cache',
    'X-AUTH-TOKEN':src.config.SOURCE_AUTH_TOKEN
    }
    
    try:
        response: requests.Response = requests.get(url=endpoint_url,headers=headers, verify=False)
        response.raise_for_status()
        logger.info(f'API call to endpoint {endpoint_url} sucessful with code {response.status_code}')
        return response
    except requests.exceptions.HTTPError as e:
        logger.error(f'HTTP Error occurred: {e}')
        raise
    except requests.exceptions.RequestException as e:
        logger.error(f'A request error ocurred: {e}')
        raise

def put_method_source_api(endpoint_url:str,payload:dict) -> requests.Response:
    '''
    Blanket method to perform an API PUT Method with the Centreon API Authentication token inserted in the headers for the source platform
    Parameters:
    Endpoint URL
    Payload
    Returns '''
    headers: dict = {
    'Accept': 'application/json',
    'Cache-Control':'no-cache',
    'X-AUTH-TOKEN':src.config.SOURCE_AUTH_TOKEN
    }
    
    try:
        response: requests.Response = requests.put(url=endpoint_url,headers=headers,json=payload, verify=False)
        response.raise_for_status()
        logger.info(f'API call to endpoint {endpoint_url} sucessful with code {response.status_code}')
        return response
    except requests.exceptions.HTTPError as e:
        logger.error(f'HTTP Error occurred: {e}')
        raise
    except requests.exceptions.RequestException as e:
        logger.error(f'A request error ocurred: {e}')
        raise

def post_method_source_api(endpoint_url:str,payload:dict) -> requests.Response:
    '''
    Blanket method to perform an API POST Method with the Centreon API Authentication token inserted in the headers for the source platform
    Parameters:
    Endpoint URL
    Payload
    Returns '''
    headers: dict = {
    'Accept': 'application/json',
    'Cache-Control':'no-cache',
    'X-AUTH-TOKEN':src.config.SOURCE_AUTH_TOKEN
    }
    
    try:
        response: requests.Response = requests.post(url=endpoint_url,headers=headers,json=payload, verify=False)
        response.raise_for_status()
        logger.info(f'API call to endpoint {endpoint_url} sucessful with code {response.status_code}')
        return response
    except requests.exceptions.HTTPError as e:
        logger.error(f'HTTP Error occurred: {e}')
        raise
    except requests.exceptions.RequestException as e:
        logger.error(f'A request error ocurred: {e}')
        raise


