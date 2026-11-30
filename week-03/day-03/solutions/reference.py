def record_result(logger, asset_id, success):
    if success:
        logger.info('asset %s succeeded',asset_id)
    else:
        logger.warning('asset %s failed',asset_id)
