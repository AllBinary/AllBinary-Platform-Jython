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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.business.user.commerce.inventory.item.BasicItem import BasicItem
from ab.org.allbinary.business.user.commerce.inventory.item.OrderItemInterface import OrderItemInterface


@java_inherited_overloads
class Item(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicItem, OrderItemInterface))
    def _java_defaults(self):
        vars(self).setdefault("group", None)
        vars(self).setdefault("tax", None)
        vars(self).setdefault("shippingType", None)
        vars(self).setdefault("shippingCost", None)
        vars(self).setdefault("shippedDate", None)
        vars(self).setdefault("shippingAddress", None)
        vars(self).setdefault("special", None)

    def _init_fields(self):
        if "group" not in vars(self): self.group = None
        if "tax" not in vars(self): self.tax = None
        if "shippingType" not in vars(self): self.shippingType = None
        if "shippingCost" not in vars(self): self.shippingCost = None
        if "shippedDate" not in vars(self): self.shippedDate = None
        if "shippingAddress" not in vars(self): self.shippingAddress = None
        if "special" not in vars(self): self.special = None

    def __init__(self, *args):
        if len(args) == 1:
            Item._constructor1(self, *args)
        elif len(args) == 0:
            Item._constructor0(self, *args)
    

    @java_hints(itemHashMap="HashMap")
    def _constructor1(self, itemHashMap):
        Item._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        super(Item, self).__init__(itemHashMap)
        Item._init_fields(self)
        self.setData(itemHashMap)
    

    def _constructor0(self):
        Item._java_defaults(self)
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(Item, self).__init__()
        Item._init_fields(self)
        EMPTY = StringUtil.getInstance().EMPTY_STRING
        self.group = EMPTY
        self.tax = EMPTY
        self.shippingType = EMPTY
        self.shippingCost = EMPTY
        self.shippingAddress = StreetAddress()
    

    @java_hints(itemHashMap="HashMap")
    def setData(self, itemHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
        self.group = itemHashMap.get(ShippingMethodData.GROUP)
        self.tax = itemHashMap.get(OrderHistoryData.TAX)
        self.shippingType = itemHashMap.get(ShippingMethodData.NAME)
        self.shippingCost = itemHashMap.get(ShippingMethodData.COST)
        self.shippedDate = itemHashMap.get(OrderHistoryData.SHIPPEDDATE)
        itemHashMap.put(StreetAddressData.NAME, itemHashMap.get(ShippingAddressData.NAME))
        itemHashMap.put(StreetAddressData.STREET, itemHashMap.get(ShippingAddressData.STREET))
        itemHashMap.put(StreetAddressData.CITY, itemHashMap.get(ShippingAddressData.CITY))
        itemHashMap.put(StreetAddressData.STATE, itemHashMap.get(ShippingAddressData.STATE))
        itemHashMap.put(StreetAddressData.CODE, itemHashMap.get(ShippingAddressData.CODE))
        itemHashMap.put(StreetAddressData.COUNTRY, itemHashMap.get(ShippingAddressData.COUNTRY))
        self.shippingAddress = StreetAddress(itemHashMap)
    

    @java_hints(value="str")
    def setGroup(self, value):
        self.group = value
    

    @java_hints(value="str")
    def setTax(self, value):
        self.tax = value
    

    @java_hints(value="str")
    def setShippingType(self, value):
        self.shippingType = value
    

    @java_hints(value="str")
    def setShippingCost(self, value):
        self.shippingCost = value
    

    @java_hints(value="StreetAddress")
    def setShippingAddress(self, value):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        self.shippingAddress = value
    

    @java_hints(value="str")
    def setSpecial(self, value):
        self.special = value
    

    def getGroup(self):
        return self.group
    

    def getTax(self):
        return self.tax
    

    def getShippingType(self):
        return self.shippingType
    

    def getShippingCost(self):
        return self.shippingCost
    

    def getShippingAddress(self):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        return self.shippingAddress
    

    def getSpecial(self):
        return self.special
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
        hashMap = java_super_call(super(Item, self), "toHashMap")
        hashMap.put(ShippingMethodData.GROUP, self.group)
        hashMap.put(OrderHistoryData.TAX, self.tax)
        hashMap.put(ShippingMethodData.NAME, self.shippingType)
        hashMap.put(ShippingMethodData.COST, self.shippingCost)
        hashMap.put(OrderHistoryData.SHIPPEDDATE, self.shippedDate)
        hashMap.put(EntryData.getInstance().SPECIAL, self.special)
        return hashMap
# from java.util.HashMap import HashMap
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.business.user.address.StreetAddressData import StreetAddressData
# from org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
# from org.allbinary.business.user.commerce.money.MoneyException import MoneyException
# from org.allbinary.business.user.commerce.shipping.ShippingMethodData import ShippingMethodData
# from org.allbinary.logic.string.StringUtil import StringUtil


