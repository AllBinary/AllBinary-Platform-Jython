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
class OrderInterface(object):
    

    def setShippingMethod(self, shippingType):
        raise NotImplementedError()
    

    def setPaymentMethod(self, value):
        raise NotImplementedError()
    

    def setSpecial(self, special):
        raise NotImplementedError()
    

    def setStoreName(self, value):
        raise NotImplementedError()
    

    def setUserComments(self, value):
        raise NotImplementedError()
    

    def setUserCancelComments(self, value):
        raise NotImplementedError()
    

    def setStoreComments(self, value):
        raise NotImplementedError()
    

    def setStoreCancelComments(self, value):
        raise NotImplementedError()
    

    def getBasket(self):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        raise NotImplementedError()
    

    def getShippingMethod(self):
        raise NotImplementedError()
    

    def getPaymentMethod(self):
        raise NotImplementedError()
    

    def getSpecial(self):
        raise NotImplementedError()
    

    def getId(self):
        raise NotImplementedError()
    

    def getStoreName(self):
        raise NotImplementedError()
    

    def getUserComments(self):
        raise NotImplementedError()
    

    def getUserCancelComments(self):
        raise NotImplementedError()
    

    def getStoreComments(self):
        raise NotImplementedError()
    

    def getStoreCancelComments(self):
        raise NotImplementedError()
# from org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface


