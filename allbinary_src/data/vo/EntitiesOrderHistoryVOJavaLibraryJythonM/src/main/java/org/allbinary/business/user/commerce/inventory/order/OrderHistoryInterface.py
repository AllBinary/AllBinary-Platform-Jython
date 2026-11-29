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
# package org.allbinary.business.user.commerce.inventory.order

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class OrderHistoryInterface(object):
    

    def setUserName(self, value):
        raise NotImplementedError()
    

    def setDefaultShippingAddress(self, shippingAddress):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    def setBillingAddress(self, billingAddress):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    def setPaymentInfo(self, payment):
        from ab.org.allbinary.business.user.commerce.money.payment.Payment import Payment
        raise NotImplementedError()
    

    def setShipDate(self, value):
        raise NotImplementedError()
    

    def setOrderDate(self, value):
        raise NotImplementedError()
    

    def setTransDate(self, value):
        raise NotImplementedError()
    

    def setCancelDate(self, value):
        raise NotImplementedError()
    

    def setStatus(self, value):
        raise NotImplementedError()
    

    def setSubTotal(self, value):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def setShippingCost(self, value):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def setTaxes(self, value):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def setTotal(self, value):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getUserName(self):
        raise NotImplementedError()
    

    def getShippingAddress(self):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    def getBillingAddress(self):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    def getPaymentInfo(self):
        from ab.org.allbinary.business.user.commerce.money.payment.Payment import Payment
        raise NotImplementedError()
    

    def getShipDate(self):
        raise NotImplementedError()
    

    def getOrderDate(self):
        raise NotImplementedError()
    

    def getTransDate(self):
        raise NotImplementedError()
    

    def getCancelDate(self):
        raise NotImplementedError()
    

    def getStatus(self):
        raise NotImplementedError()
    

    def getSubTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getShippingCost(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getTaxes(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getPaymentMethod(self):
        raise NotImplementedError()
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.business.user.commerce.money.payment.Payment import Payment


