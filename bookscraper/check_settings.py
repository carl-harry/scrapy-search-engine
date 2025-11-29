from scrapy.utils.project import get_project_settings

s = get_project_settings()
for key, value in s.items():
    print(key, "=", value)
    
print("CONCURRENT_REQUESTS =", s.getint("CONCURRENT_REQUESTS"))
