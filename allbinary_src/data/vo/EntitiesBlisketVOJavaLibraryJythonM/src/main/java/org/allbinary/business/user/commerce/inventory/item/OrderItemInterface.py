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
# package org.allbinary.business.user.commerce.inventory.item

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface


# Java interface
@java_inherited_overloads
class OrderItemInterface(ItemInterface):
    

    def setGroup(self, value):
        raise NotImplementedError()
    

    def setTax(self, value):
        raise NotImplementedError()
    

    def setShippingType(self, value):
        raise NotImplementedError()
    

    def setShippingCost(self, value):
        raise NotImplementedError()
    

    def setShippingAddress(self, value):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    def setSpecial(self, value):
        raise NotImplementedError()
    

    def getGroup(self):
        raise NotImplementedError()
    

    def getTax(self):
        raise NotImplementedError()
    

    def getShippingType(self):
        raise NotImplementedError()
    

    def getShippingCost(self):
        raise NotImplementedError()
    

    def getShippingAddress(self):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    def getSpecial(self):
        raise NotImplementedError()
# from org.allbinary.business.user.address.StreetAddress import StreetAddress


