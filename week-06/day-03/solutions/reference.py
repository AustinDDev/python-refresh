def collect_pages(fetch, max_pages=100):
    cursor=None; seen=set(); items=[]
    for _ in range(max_pages):
        page=fetch(cursor)
        items.extend(page['items'])
        cursor=page.get('next')
        if cursor is None: return items
        if cursor in seen: raise RuntimeError('repeated cursor')
        seen.add(cursor)
    raise RuntimeError('page limit exceeded')
