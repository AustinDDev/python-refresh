import tomllib
def read_dependencies(text: str):
    return tomllib.loads(text).get('project',{}).get('dependencies',[])
