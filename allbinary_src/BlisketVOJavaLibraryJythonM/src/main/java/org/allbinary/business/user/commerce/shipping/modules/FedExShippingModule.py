# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.business.user.commerce.shipping.modules

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.business.user.commerce.shipping.modules.ShippingInterface import ShippingInterface


class FedExShippingModule(ShippingInterface):

    def _init_fields(self):
        self.name = "FedEx"
        self.description = "Fast Mail"
    

    def __init__(self):
        FedExShippingModule._init_fields(self)
    

    def getCost(self, order):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return Money()
    

    def getDescription(self):
        return self.description
    

    def getName(self):
        return self.name
# from org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
# from org.allbinary.business.user.commerce.money.Money import Money


