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


class BasicWeightShippingModule(ShippingInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        self.name = "Basic Shipping (5 to 7 working days)"
        self.description = "We will soon provide a variety of shipping methods."
    

    def __init__(self):
        BasicWeightShippingModule._init_fields(self)
    

    def getCost(self, order):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        basket = order.getBasket()
        money = Money()
        money.add(basket.getTotalWeight())
        money.multiply(1)
        money.add("3.50")
        return money
    

    def getDescription(self):
        return self.description
    

    def getName(self):
        return self.name
# from org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
# from org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.string.CommonStrings import CommonStrings


