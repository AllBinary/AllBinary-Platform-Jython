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
# package org.allbinary.business.context.modules.storefront.statistics.inventory

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsInterface import StoreFrontInventoryStatisticsInterface


class StoreFrontInventoryStatistics(StoreFrontInventoryStatisticsInterface):

    def _init_fields(self):
        if "totalNumberOfItems" not in vars(self): self.totalNumberOfItems = 0
        if "totalInventorySaleValueMoney" not in vars(self): self.totalInventorySaleValueMoney = None
    

    def __init__(self, storeFrontInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityInterface import InventoryEntityInterface
        StoreFrontInventoryStatistics._init_fields(self)
        self.totalInventorySaleValueMoney = Money()
        inventoryEntityInterface = InventoryEntityFactory.getInstance().getInventoryEntityInstance()
        itemVector = inventoryEntityInterface.getItems(storeFrontInterface)
        size = itemVector.size()
        for index in range(0, size):
            itemInterface = itemVector.get(index)
            numberInStock = int(unicode(itemInterface.getNumber()))
            self.totalNumberOfItems = self.totalNumberOfItems + numberInStock
            itemPriceMoney = itemInterface.getPrice()
            itemPriceMoney.multiply(numberInStock)
            self.totalInventorySaleValueMoney.add(unicode(itemPriceMoney))
    

    def getNumber(self):
        return int(self.totalNumberOfItems)
    

    def getTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.totalInventorySaleValueMoney
    

    def toHashMap(self):
        from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsData import StoreFrontInventoryStatisticsData
        from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsData import StoreFrontInventoryStatisticsData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(StoreFrontInventoryStatisticsData.getInstance().NUMBEROFITEMS, unicode(self.getNumber()))
        hashMap.put(StoreFrontInventoryStatisticsData.getInstance().TOTALVALUE, unicode(self.getTotal()))
        return hashMap
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return None
    

    def getKey(self):
        return None
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityInterface import InventoryEntityInterface
# from org.allbinary.logic.StdUtil import StdUtil


