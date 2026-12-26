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
# package org.allbinary.business.context.modules.storefront.statistics

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class RealTimeStoreFrontStatisticsView(DomNodeInterface):

    def _init_fields(self):
        if "storeFrontStatisticsInterface" not in vars(self): self.storeFrontStatisticsInterface = None
        if "userRole" not in vars(self): self.userRole = None
    

    @java_hints(storeFrontStatisticsInterface="StoreFrontStatisticsInterface", userRole="UserRole")
    def __init__(self, storeFrontStatisticsInterface, userRole):
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        RealTimeStoreFrontStatisticsView._init_fields(self)
        self.storeFrontStatisticsInterface = storeFrontStatisticsInterface
        self.userRole = userRole
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.context.modules.storefront.statistics.StoreFrontStatisticsData import StoreFrontStatisticsData
        from ab.org.allbinary.business.context.modules.storefront.statistics.advertisements.StoreFrontAdvertisementsStatisticsInterface import StoreFrontAdvertisementsStatisticsInterface
        from ab.org.allbinary.business.context.modules.storefront.statistics.advertisements.StoreFrontAdvertisementsStatisticsView import StoreFrontAdvertisementsStatisticsView
        from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsInterface import StoreFrontInventoryStatisticsInterface
        from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsView import StoreFrontInventoryStatisticsView
        from ab.org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatisticsInterface import StoreFrontOrdersHistoryStatisticsInterface
        from ab.org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatisticsView import StoreFrontOrdersHistoryStatisticsView
        from ab.org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatisticsInterface import StoreFrontUsersStatisticsInterface
        from ab.org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatisticsView import StoreFrontUsersStatisticsView
        from ab.org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(StoreFrontStatisticsData.getInstance().NAME)
        storeFrontAdvertisementsStatisticsInterface = self.storeFrontStatisticsInterface.getAdvertisements()
        storeFrontAdvertisementsStatisticsDomNodeInterface = StoreFrontAdvertisementsStatisticsView(storeFrontAdvertisementsStatisticsInterface)
        node.appendChild(storeFrontAdvertisementsStatisticsDomNodeInterface.toXmlNode(document))
        storeFrontInventoryStatisticsInterface = self.storeFrontStatisticsInterface.getInventory()
        storeFrontInventoryStatisticsDomNodeInterface = StoreFrontInventoryStatisticsView(storeFrontInventoryStatisticsInterface)
        node.appendChild(storeFrontInventoryStatisticsDomNodeInterface.toXmlNode(document))
        storeFrontOrdersHistoryStatisticsInterface = self.storeFrontStatisticsInterface.getOrders()
        storeFrontOrdersHistoryStatisticsDomNodeInterface = StoreFrontOrdersHistoryStatisticsView(storeFrontOrdersHistoryStatisticsInterface)
        node.appendChild(storeFrontOrdersHistoryStatisticsDomNodeInterface.toXmlNode(document))
        if self.userRole is UserRoleFactory.getInstance().ADMINISTRATOR:
            storeFrontUsersStatisticsInterface = self.storeFrontStatisticsInterface.getUsers()
            storeFrontUsersStatisticsDomNodeInterface = StoreFrontUsersStatisticsView(storeFrontUsersStatisticsInterface)
            node.appendChild(storeFrontUsersStatisticsDomNodeInterface.toXmlNode(document))
        return node
# from org.allbinary.business.context.modules.storefront.statistics.advertisements.StoreFrontAdvertisementsStatisticsInterface import StoreFrontAdvertisementsStatisticsInterface
# from org.allbinary.business.context.modules.storefront.statistics.advertisements.StoreFrontAdvertisementsStatisticsView import StoreFrontAdvertisementsStatisticsView
# from org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsInterface import StoreFrontInventoryStatisticsInterface
# from org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsView import StoreFrontInventoryStatisticsView
# from org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatisticsInterface import StoreFrontOrdersHistoryStatisticsInterface
# from org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatisticsView import StoreFrontOrdersHistoryStatisticsView
# from org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatisticsInterface import StoreFrontUsersStatisticsInterface
# from org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatisticsView import StoreFrontUsersStatisticsView
# from org.allbinary.business.user.role.UserRole import UserRole
# from org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


