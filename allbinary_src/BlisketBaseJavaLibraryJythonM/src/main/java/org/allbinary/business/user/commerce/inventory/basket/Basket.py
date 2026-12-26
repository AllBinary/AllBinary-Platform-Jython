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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import java_bases
# from java.io.Serializable import Serializable
from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface


class Basket(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasketInterface, object))

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        self.items = StdUtil.getInstance().createHashMap()
    

    def __init__(self):
        Basket._init_fields(self)
    

    @java_hints(id="str", num="str")
    def addItem(self, id, num):
        if self.items.containsKey(id):
            oldNumStr = java_new_string(self.items.get(id))
            oldNumInt = int(oldNumStr)
            numInt = int(num)
            newNumInt = int((_jw if [_jw for _jw in (int(oldNumInt) + int(numInt),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            self.items.put(id, unicode(newNumInt))
        else:
            self.items.put(id, num)
    

    @java_hints(id="str")
    def removeItem(self, id):
        self.items.remove(id)
    

    @java_hints(id="str", num="str")
    def adjustItem(self, id, num):
        if int(int(num)) > 0:
            self.items.put(id, num)
        else:
            self.items.remove(id)
    

    def getTotalWeight(self):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
        itemsAndNumberInBasket = self.getItems()
        totalWeight = Money()
        if itemsAndNumberInBasket.size() > 0:
            items = itemsAndNumberInBasket.keySet()
            product = None
            weightFloat = None
            itemArray = items.toArray()
            size = len(itemArray)
            for index in range(0, size):
                product = java_new_string(itemArray[index])
                weightFloat = float(InventoryEntity().getWeight(product))
                weightFloat = float(float(self.getNumberOf(product)) * float(weightFloat))
                (getattr(totalWeight, "add_j1_2", totalWeight.add) if type(totalWeight).__name__ == "Money" else totalWeight.add)(unicode(weightFloat))
        return unicode(totalWeight)
    

    def getNumberOfItems(self):
        return int(self.items.size())
    

    def getIds(self):
        from ab.java.util.Set import Set
        set = self.items.keySet()
        return set
    

    def getItems(self):
        from ab.java.util.HashMap import HashMap
        return self.items
    

    @java_hints(product="str")
    def getNumberOf(self, product):
        numStr = self.items.get(product)
        return int(numStr)
    

    # throws MoneyException
    def getSubTotal(self):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        itemsAndNumberInBasket = self.getItems()
        subTotal = Money()
        if itemsAndNumberInBasket.size() > 0:
            items = itemsAndNumberInBasket.keySet()
            inventoryEntityFactory = InventoryEntityFactory.getInstance()
            inventoryEntity = inventoryEntityFactory.getInventoryEntityInstance()
            itemArray = items.toArray()
            size = len(itemArray)
            for index in range(0, size):
                product = java_new_string(itemArray[index])
                itemInterface = inventoryEntity.getItem(product)
                productTotal = itemInterface.getPrice()
                (getattr(productTotal, "multiply_j1_2", productTotal.multiply) if type(productTotal).__name__ == "Money" else productTotal.multiply)(int(self.getNumberOf(product)))
                (getattr(subTotal, "add_j1_2", subTotal.add) if type(subTotal).__name__ == "Money" else subTotal.add)(unicode(productTotal))
        return subTotal
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.business.user.commerce.money.MoneyException import MoneyException
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.logic.StdUtil import StdUtil


