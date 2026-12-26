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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class OrderInterface(object):
    

    @java_hints(shippingType="str")
    def setShippingMethod(self, shippingType):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPaymentMethod(self, value):
        raise NotImplementedError()
    

    @java_hints(special="str")
    def setSpecial(self, special):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setStoreName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setUserComments(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setUserCancelComments(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setStoreComments(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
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


