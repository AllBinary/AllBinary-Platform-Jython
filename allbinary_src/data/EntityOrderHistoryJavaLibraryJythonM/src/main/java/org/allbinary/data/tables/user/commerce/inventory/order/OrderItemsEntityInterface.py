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
class OrderItemsEntityInterface(BasicDataTableInterface):
    

    @java_hints(orderId="str", groupId="str", status="str")
    def setStatus(self, orderId, groupId, status):
        raise NotImplementedError()
    

    @java_hints(orderId="str")
    def isEverythingShipped(self, orderId):
        raise NotImplementedError()
    

    @java_hints(orderId="str")
    def getBasketReview(self, orderId):
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketReview import BasketReview
        raise NotImplementedError()
    

    @java_hints(userName="str", order="OrderInterface")
    def insert_j2(self, userName, order):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        raise NotImplementedError()
    

    @java_hints(values="BasicArrayList")
    def insert_j1(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()

    def insert(self, *args):
        implementation = OrderItemsEntityInterface.__dict__.get("insert_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OrderItemsEntityInterface)(*args)
        return super(OrderItemsEntityInterface, self).insert(*args)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.commerce.inventory.basket.BasketReview import BasketReview
# from org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface


