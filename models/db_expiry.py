import logging
from datetime import datetime, timedelta

from odoo import models, api#type:ignore

_logger = logging.getLogger(__name__) # Define logger at the module level

class DBExpiryBypass(models.Model):
    _name = 'custom.db.expiry'
    _description = 'DB Expiry Extender'

    @api.model
    def extend_expiration(self):
        """Sets the DB expiration date to 30 days in the future."""
        config_param = self.env['ir.config_parameter'].sudo()
        
        # Calculate the new expiration date
        new_date = (datetime.now() + timedelta(days=30)).strftime('%Y-%m-%d')
        
        # Set the system parameter
        config_param.set_param('database.expiration_date', new_date)
        
        _logger.info(f"Database expiration date successfully extended to: {new_date}")
        
        return True