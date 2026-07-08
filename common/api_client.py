import requests
import pytest
import os

import yaml

from common.logger import logger

class ApiClient:
    def __init__(self, base_url=None):
        if base_url is None:
            # 配置文件路径：项目根目录/data/config.yaml
            config_path = os.path.join(
                os.path.dirname(os.path.dirname(__file__)),
                'data',
                'config.yaml'
            )
            with open(config_path, 'r') as f:
                config = yaml.safe_load(f)
                base_url = config['base_url']
        self.base_url = base_url
        self.session = requests.Session()


    """get"""
    def get(self,endpoint,**kwargs):
        url = f"{self.base_url}{endpoint}"#get  url=拼接base_url 占位符
        logger.info(f"GET {url}") #日志？
        return self.session.get(url,**kwargs)

    """post"""
    def post(self,endpoint,**kwargs):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"POST {url}")
        if 'json' in kwargs:
            logger.info(f"请求体:{kwargs['json']}")
        return self.session.post(url,**kwargs)

    """put"""
    def put(self,endpoint,**kwargs):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"PUT {url}")
        return self.session.put(url,**kwargs)

    """delete"""
    def delete(self,endpoint,**kwargs):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"DELETE {url}")
        return self.session.delete(url,**kwargs)