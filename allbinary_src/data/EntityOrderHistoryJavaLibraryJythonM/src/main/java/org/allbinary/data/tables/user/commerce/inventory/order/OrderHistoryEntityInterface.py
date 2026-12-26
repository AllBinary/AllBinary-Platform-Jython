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
# package org.allbinary.data.tables.user.commerce.inventory.order

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tables.BasicDataTableInterface import BasicDataTableInterface


# Java interface
@java_inherited_overloads
class OrderHistoryEntityInterface(BasicDataTableInterface):
    

    @java_hints(userName="str", order="Order")
    def insert(self, userName, order):
        from ab.org.allbinary.business.user.commerce.inventory.order.Order import Order
        raise NotImplementedError()
    

    @java_hints(orderId="str", status="str")
    def setStatus(self, orderId, status):
        raise NotImplementedError()
    

    @java_hints(orderId="str", status="str")
    def setPaymentMethod(self, orderId, status):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(storeFrontInterface="StoreFrontInterface")
    def getStoreOrders(self, storeFrontInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(userName="str")
    def getOrders_j1(self, userName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(status="str", fromDate="str", toDate="str")
    def getOrders_j3(self, status, fromDate, toDate):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()

    def getOrders(self, *args):
        implementation = OrderHistoryEntityInterface.__dict__.get("getOrders_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OrderHistoryEntityInterface)(*args)
        return super(OrderHistoryEntityInterface, self).getOrders(*args)
    

    # throws Exception
    @java_hints(id="str")
    def getOrder(self, id):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(whereHashMap="HashMap", orderHashMap="HashMap")
    def update(self, whereHashMap, orderHashMap):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.order.Order import Order
# from org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory


