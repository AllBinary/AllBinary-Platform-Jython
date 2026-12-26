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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface


# Java interface
@java_inherited_overloads
class OrderItemInterface(ItemInterface):
    

    @java_hints(value="str")
    def setGroup(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTax(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setShippingType(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setShippingCost(self, value):
        raise NotImplementedError()
    

    @java_hints(value="StreetAddress")
    def setShippingAddress(self, value):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    @java_hints(value="str")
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


