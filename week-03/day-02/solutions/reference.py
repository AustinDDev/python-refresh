import json
def load_config(text, overrides):
    config={'timeout':10,'format':'csv'}
    config.update(json.loads(text))
    config.update(overrides)
    if set(config)!={'timeout','format'} or type(config['timeout']) is not int or config['timeout']<=0 or config['format'] not in ('csv','json'):
        raise ValueError('invalid config')
    return config
