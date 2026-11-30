def validate_asset(record):
    if not all(isinstance(record.get(k),str) and record[k].strip() for k in ('id','hostname')):
        raise ValueError('invalid asset')
    return {**record,'hostname':record['hostname'].strip().lower()}
