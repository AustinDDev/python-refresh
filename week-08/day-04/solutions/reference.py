def publish_report(report, writer, dry_run=False):
    if dry_run: return False
    writer(report)
    return True
