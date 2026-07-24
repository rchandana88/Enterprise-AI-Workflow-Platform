services = {}

def register_service(name, service):
    services[name] = service

def get_service(name):
    return services.get(name)
