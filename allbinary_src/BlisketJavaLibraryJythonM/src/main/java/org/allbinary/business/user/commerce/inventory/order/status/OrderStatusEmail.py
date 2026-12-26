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
# package org.allbinary.business.user.commerce.inventory.order.status

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class OrderStatusEmail(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
        if "orderHistory" not in vars(self): self.orderHistory = None
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
        if "user" not in vars(self): self.user = None
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", orderHistory="OrderHistory")
    def __init__(self, abeClientInformation, orderHistory):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        from ab.org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        OrderStatusEmail._init_fields(self)
        self.abeClientInformation = abeClientInformation
        self.orderHistory = orderHistory
        storeName = orderHistory.getStoreName()
        self.storeFrontInterface = StoreFrontFactory.getInstance(storeName)
        self.user = UserEntityFactory.getInstance().getUser(orderHistory.getUserName())
    

    # throws Exception
    def process(self):
        self.notifyStoreAdmin()
        self.notifyUser()
    

    # throws Exception
    def notifyStoreAdmin(self):
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
        from ab.org.allbinary.logic.communication.smtp.event.handler.UserEmailEventHandler import UserEmailEventHandler
        from ab.org.allbinary.logic.communication.smtp.event.handler.factory.AdminUserEmailEventHandlerSingletons import AdminUserEmailEventHandlerSingletons
        from ab.org.allbinary.logic.communication.smtp.event.handler.factory.StoreAdminUserEmailEventHandlerSingletons import StoreAdminUserEmailEventHandlerSingletons
        from ab.org.allbinary.logic.communication.smtp.info.AdminEmailInfo import AdminEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.StoreEmailInfo import StoreEmailInfo
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
                self.logUtil.putF("Order Email", self, "emailStoreAdmin")
            adminEmailSubject = "Order " + (_js if [_js for _js in (self.orderHistory.getStatus(),)][0] is not None else "null") + " Attempt"
            adminEmailTextBody = "Order attempt: " + (_js if [_js for _js in (self.orderHistory.getId(),)][0] is not None else "null") + " Preprocessing by: " + (_js if [_js for _js in (self.user.getUserName(),)][0] is not None else "null")
            adminBasicEmailInfo = AdminEmailInfo(adminEmailSubject, adminEmailTextBody)
            storeAdminBasicEmailInfo = StoreEmailInfo(self.storeFrontInterface, adminEmailSubject, adminEmailTextBody)
            storeAdminEmailInfo = EmailInfo(storeAdminBasicEmailInfo)
            adminEmailInfo = EmailInfo(adminBasicEmailInfo)
            userEmailEventNameData = UserEmailEventNameData.getInstance(self.orderHistory.getStatus())
            adminUserEmailEventHandler = AdminUserEmailEventHandlerSingletons.getInstance().getInstance(self.abeClientInformation, userEmailEventNameData)
            storeAdminUserEmailEventHandler = StoreAdminUserEmailEventHandlerSingletons.getInstance().getInstance(userEmailEventNameData, self.abeClientInformation, self.storeFrontInterface)
            storeAdminUserEmailEventHandler.receiveEmailInfo(userEmailEventNameData, storeAdminEmailInfo)
            adminUserEmailEventHandler.receiveEmailInfo(userEmailEventNameData, adminEmailInfo)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "emailAdmin", e)
    

    # throws Exception
    def notifyUser(self):
        from ab.org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
        from ab.org.allbinary.logic.communication.smtp.event.handler.UserEmailEventHandler import UserEmailEventHandler
        from ab.org.allbinary.logic.communication.smtp.event.handler.factory.UserEmailEventHandlerSingletons import UserEmailEventHandlerSingletons
        from ab.org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
        from ab.org.allbinary.logic.communication.smtp.info.StoreEmailInfo import StoreEmailInfo
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
                self.logUtil.putF("Email User", self, "notifyUser()")
            subject = "Order " + (_js if [_js for _js in (self.orderHistory.getStatus(),)][0] is not None else "null") + " Attempt"
            textBody = "Order attempt: " + (_js if [_js for _js in (self.orderHistory.getId(),)][0] is not None else "null") + " Preprocessing by: " + (_js if [_js for _js in (self.user.getUserName(),)][0] is not None else "null")
            basicEmailInfo = StoreEmailInfo(self.storeFrontInterface, subject, textBody)
            emailInfo = EmailInfo(basicEmailInfo)
            userEmailEventNameData = UserEmailEventNameData.getInstance(self.orderHistory.getStatus())
            userEmailEventHandler = UserEmailEventHandlerSingletons.getInstance().getInstance(self.abeClientInformation, userEmailEventNameData, self.user)
            userEmailEventHandler.receiveEmailInfo(userEmailEventNameData, emailInfo)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGINGERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "notifyUser", e)
            raise e
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
# from org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.smtp.event.UserEmailEventNameData import UserEmailEventNameData
# from org.allbinary.logic.communication.smtp.event.handler.UserEmailEventHandler import UserEmailEventHandler
# from org.allbinary.logic.communication.smtp.event.handler.factory.AdminUserEmailEventHandlerSingletons import AdminUserEmailEventHandlerSingletons
# from org.allbinary.logic.communication.smtp.event.handler.factory.StoreAdminUserEmailEventHandlerSingletons import StoreAdminUserEmailEventHandlerSingletons
# from org.allbinary.logic.communication.smtp.event.handler.factory.UserEmailEventHandlerSingletons import UserEmailEventHandlerSingletons
# from org.allbinary.logic.communication.smtp.info.AdminEmailInfo import AdminEmailInfo
# from org.allbinary.logic.communication.smtp.info.BasicEmailInfo import BasicEmailInfo
# from org.allbinary.logic.communication.smtp.info.EmailInfo import EmailInfo
# from org.allbinary.logic.communication.smtp.info.StoreEmailInfo import StoreEmailInfo
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


