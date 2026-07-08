import logging
logging.basicConfig(
    level=logging.INFO,#显示只在info及以上的日志
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',#输出格式 时间 日志来源 日志级别 实际要打印的信息
)
logger = logging.getLogger(__name__) #logging.getLogger命名为logger