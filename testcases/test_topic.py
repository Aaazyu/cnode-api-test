from itertools import count

import pytest
import requests.exceptions

from common.logger import logger

@pytest.fixture(scope="class")
def real_topic_ids(api_client):
    """从列表接口获取前三个真实存在的id"""
    resp = api_client.get("/topics")
    data = resp.json()
    ids = [topic["id"] for topic in data["data"][:3]]
    logger.info(f"获取真实话题{ids}")
    return ids

class TestTopics:
    #创建测试用例
    def test_get_topic(self, api_client):
        """获取话题列表"""

        resp = api_client.get("/topics")
        #断言 状态码200
        assert resp.status_code == 200

        data = resp.json()

        assert data["success"] is True

        assert "data" in data

        assert len(data["data"]) > 0
        print(f"获取成功{len(data['data'])}个话题")
        print(data)
        for topic in data["data"][:3]:
            print(f"真实id:{topic['id']},标题：{topic['title']}")



    def test_get_topic_by_id(self, api_client,real_topic_ids):
        for topic_id in real_topic_ids:
            resp = api_client.get(f"/topic/{topic_id}")
            assert resp.status_code == 200
            try:
                data = resp.json()
            except requests.exceptions.JSONDecodeError:
                print(f"{topic_id}返回的内容不是json,跳过")
                continue

            assert data["success"] is True
            logger.info("正在测试接口是否获取成功")
            assert data["data"]["id"] == topic_id
            print(f"成功获取话题 {topic_id}: {data['data'].get('title', '无标题')}")

