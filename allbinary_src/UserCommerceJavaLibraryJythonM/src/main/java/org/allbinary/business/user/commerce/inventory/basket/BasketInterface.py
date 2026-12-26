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
# package org.allbinary.business.user.commerce.inventory.basket

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class BasketInterface(object):
    

    @java_hints(id="str", num="str")
    def addItem(self, id, num):
        raise NotImplementedError()
    

    @java_hints(id="str")
    def removeItem(self, id):
        raise NotImplementedError()
    

    @java_hints(id="str", num="str")
    def adjustItem(self, id, num):
        raise NotImplementedError()
    

    def getTotalWeight(self):
        raise NotImplementedError()
    

    def getNumberOfItems(self):
        raise NotImplementedError()
    

    def getIds(self):
        from ab.java.util.Set import Set
        raise NotImplementedError()
    

    def getItems(self):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
    

    @java_hints(product="str")
    def getNumberOf(self, product):
        raise NotImplementedError()
    

    # throws MoneyException
    def getSubTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.business.user.commerce.money.MoneyException import MoneyException


