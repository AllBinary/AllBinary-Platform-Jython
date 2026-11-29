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
    

    def addItem(self, id, num):
        if self.items.containsKey(id):
            oldNumStr = unicode(self.items.get(id))
            oldNumInt = unicode(oldNumStr)
            numInt = unicode(num)
            newNumInt = int(int(oldNumInt) + int(numInt))
            self.items.put(id, unicode(newNumInt))
        else:
            self.items.put(id, num)
    

    def removeItem(self, id):
        self.items.remove(id)
    

    def adjustItem(self, id, num):
        if int(unicode(num)) > 0:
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
                product = unicode(itemArray[index])
                weightFloat = float(InventoryEntity().getWeight(product))
                weightFloat = float(float(self.getNumberOf(product)) * float(weightFloat))
                totalWeight.add(unicode(weightFloat))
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
    

    def getNumberOf(self, product):
        numStr = self.items.get(product)
        return unicode(numStr)
    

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
                product = unicode(itemArray[index])
                itemInterface = inventoryEntity.getItem(product)
                productTotal = itemInterface.getPrice()
                productTotal.multiply(int(self.getNumberOf(product)))
                subTotal.add(unicode(productTotal))
        return subTotal
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.business.user.commerce.money.MoneyException import MoneyException
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.logic.StdUtil import StdUtil


