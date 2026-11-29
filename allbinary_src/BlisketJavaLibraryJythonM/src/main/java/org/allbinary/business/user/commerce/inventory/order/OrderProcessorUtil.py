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
# package org.allbinary.business.user.commerce.inventory.order

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OrderProcessorUtil(object):
    instance = None

    def _init_fields(self):
        self.ORDER_PROCESSED = "Order Processed"

    def __init__(self):
        OrderProcessorUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return OrderProcessorUtil.instance
    

    # throws Exception
    def process(self, userName, order):
        from ab.org.allbinary.data.generator.OrderIdGenerator import OrderIdGenerator
        from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntity import OrderHistoryEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderItemsEntity import OrderItemsEntity
        orderItems = OrderItemsEntity()
        orderHistory = OrderHistoryEntity()
        order.setId(OrderIdGenerator().getNext())
        orderItems.insert(userName, order)
        orderHistory.insert(userName, order)
        return self.ORDER_PROCESSED
# from org.allbinary.data.generator.OrderIdGenerator import OrderIdGenerator
# from org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntity import OrderHistoryEntity
# from org.allbinary.data.tables.user.commerce.inventory.order.OrderItemsEntity import OrderItemsEntity


def _OrderProcessorUtil_instance():
    return OrderProcessorUtil()

lazy_static(OrderProcessorUtil, "instance", _OrderProcessorUtil_instance)

