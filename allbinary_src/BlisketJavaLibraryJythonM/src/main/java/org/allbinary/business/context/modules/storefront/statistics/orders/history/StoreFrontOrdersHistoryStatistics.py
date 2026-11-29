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
# package org.allbinary.business.context.modules.storefront.statistics.orders.history

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatisticsInterface import StoreFrontOrdersHistoryStatisticsInterface


class StoreFrontOrdersHistoryStatistics(StoreFrontOrdersHistoryStatisticsInterface):

    def _init_fields(self):
        if "numberOfOrdersLong" not in vars(self): self.numberOfOrdersLong = None
        if "subTotalMoney" not in vars(self): self.subTotalMoney = None
        if "shippingCostMoney" not in vars(self): self.shippingCostMoney = None
        if "taxesMoney" not in vars(self): self.taxesMoney = None
        if "totalMoney" not in vars(self): self.totalMoney = None
    

    def __init__(self, storeFrontInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryInterface import OrderHistoryInterface
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityFactory import OrderHistoryEntityFactory
        from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityInterface import OrderHistoryEntityInterface
        StoreFrontOrdersHistoryStatistics._init_fields(self)
        self.subTotalMoney = Money()
        self.shippingCostMoney = Money()
        self.taxesMoney = Money()
        self.totalMoney = Money()
        orderHistoryEntityInterface = OrderHistoryEntityFactory.getInstance()
        orderHistoryInterfaceVector = orderHistoryEntityInterface.getStoreOrders(storeFrontInterface)
        numberOfOrders = 0
        orderHistoryInterface = None
        size = orderHistoryInterfaceVector.size()
        for index in range(0, size):
            orderHistoryInterface = orderHistoryInterfaceVector.get(index)
            numberOfOrders = numberOfOrders + 1
            self.subTotalMoney.add(orderHistoryInterface.getSubTotal())
            self.shippingCostMoney.add(orderHistoryInterface.getShippingCost())
            self.taxesMoney.add(orderHistoryInterface.getTaxes())
            self.totalMoney.add(orderHistoryInterface.getTotal())
        self.numberOfOrdersLong = int(numberOfOrders)
    

    def getNumberOfOrders(self):
        return self.numberOfOrdersLong
    

    def getSubTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.subTotalMoney
    

    def getShippingCost(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.shippingCostMoney
    

    def getTaxes(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.taxesMoney
    

    def getTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.totalMoney
    

    def toHashMap(self):
        from ab.org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatisticsData import StoreFrontOrdersHistoryStatisticsData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        storeFrontOrdersHistoryStatisticsData = StoreFrontOrdersHistoryStatisticsData.getInstance()
        hashMap.put(storeFrontOrdersHistoryStatisticsData.NUMBEROFORDERS, unicode(self.getNumberOfOrders()))
        hashMap.put(storeFrontOrdersHistoryStatisticsData.SUBTOTAL, unicode(self.getSubTotal()))
        hashMap.put(storeFrontOrdersHistoryStatisticsData.SHIPPINGCOST, unicode(self.getShippingCost()))
        hashMap.put(storeFrontOrdersHistoryStatisticsData.TAXES, unicode(self.getTaxes()))
        hashMap.put(storeFrontOrdersHistoryStatisticsData.TOTAL, unicode(self.getTotal()))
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
# from org.allbinary.business.user.commerce.inventory.order.OrderHistoryInterface import OrderHistoryInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityFactory import OrderHistoryEntityFactory
# from org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityInterface import OrderHistoryEntityInterface
# from org.allbinary.logic.StdUtil import StdUtil


