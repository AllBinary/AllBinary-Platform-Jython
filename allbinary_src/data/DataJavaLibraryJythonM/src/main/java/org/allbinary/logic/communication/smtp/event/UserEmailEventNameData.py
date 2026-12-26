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
# package org.allbinary.logic.communication.smtp.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class UserEmailEventNameData(object):
    CLASS_LOCK_OBJECT = None
    userNameEvenNameHashMap = None
    nextId = 0
    INSTALLER = None
    EXCEPTION = None
    LOGGEDEXCEPTION = None
    ERROR = None
    OUTOFMEMORY = None
    ADMINGENERATINGSTATICPAGES = None
    STOREERROROCCURRED = None
    STOREOUTOFMEMORY = None
    STORECREATED = None
    STOREOPENED = None
    STORECLOSED = None
    STOREGENERATINGSTATICPAGES = None
    PRODUCTISOUT = None
    PRODUCTISAVAILABLE = None
    PRODUCTISOLD = None
    PRODUCTISONSALE = None
    PRODUCTSALEISOVER = None
    ORDERPREPROCESSING = None
    ORDERPROCESSING = None
    ORDERCANCELLED = None
    ORDERPARTIALLYSHIPPED = None
    ORDERSHIPPED = None
    QUOTEREQUEST = None
    NEWPASSWORD = None
    _lock = threading.RLock()

    def _init_fields(self):
        self.lockObject = object()
        if "eventNameId" not in vars(self): self.eventNameId = 0
        if "eventHandlerName" not in vars(self): self.eventHandlerName = None
    

    @java_hints(eventHandlerName="str")
    def __init__(self, eventHandlerName):
        UserEmailEventNameData._init_fields(self)
        self.eventHandlerName = eventHandlerName
        self.initNextId()
        UserEmailEventNameData.userNameEvenNameHashMap.put(self.eventHandlerName, self)
    

    def initNextId(self):
        with java_monitor(self.lockObject):
            self.eventNameId = UserEmailEventNameData.nextId
            UserEmailEventNameData.nextId = UserEmailEventNameData.nextId + 1 if UserEmailEventNameData.nextId != 2147483647 else -2147483648
    

    @java_hints(userEmailEventNameString="str")
    def isEvent(self, userEmailEventNameString):
        return UserEmailEventNameData.userNameEvenNameHashMap.containsKey(userEmailEventNameString)
    

    # throws Exception
    @staticmethod
    @java_hints(userEmailEventNameString="str")
    def getInstance(userEmailEventNameString):
        with java_monitor(UserEmailEventNameData.CLASS_LOCK_OBJECT):
            userEmailEventNameData = UserEmailEventNameData.userNameEvenNameHashMap.get(userEmailEventNameString)
            if userEmailEventNameData is None:
                raise Exception()
            else:
                return userEmailEventNameData
    

    def toString(self):
        return self.eventHandlerName

    def __str__(self):
        return self.toString()
# from java.util.HashMap import HashMap
# from org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
# from org.allbinary.logic.StdUtil import StdUtil


def _UserEmailEventNameData_CLASS_LOCK_OBJECT():
    return object()

lazy_static(UserEmailEventNameData, "CLASS_LOCK_OBJECT", _UserEmailEventNameData_CLASS_LOCK_OBJECT)

def _UserEmailEventNameData_userNameEvenNameHashMap():
    from ab.java.util.HashMap import HashMap
    from ab.org.allbinary.logic.StdUtil import StdUtil
    return StdUtil.getInstance().createHashMap()

lazy_static(UserEmailEventNameData, "userNameEvenNameHashMap", _UserEmailEventNameData_userNameEvenNameHashMap)

def _UserEmailEventNameData_INSTALLER():
    return UserEmailEventNameData("Installer")

lazy_static(UserEmailEventNameData, "INSTALLER", _UserEmailEventNameData_INSTALLER)

def _UserEmailEventNameData_EXCEPTION():
    return UserEmailEventNameData("Exception")

lazy_static(UserEmailEventNameData, "EXCEPTION", _UserEmailEventNameData_EXCEPTION)

def _UserEmailEventNameData_LOGGEDEXCEPTION():
    return UserEmailEventNameData("Logged Exception")

lazy_static(UserEmailEventNameData, "LOGGEDEXCEPTION", _UserEmailEventNameData_LOGGEDEXCEPTION)

def _UserEmailEventNameData_ERROR():
    return UserEmailEventNameData("Error")

lazy_static(UserEmailEventNameData, "ERROR", _UserEmailEventNameData_ERROR)

def _UserEmailEventNameData_OUTOFMEMORY():
    return UserEmailEventNameData("Out Of Memory Error")

lazy_static(UserEmailEventNameData, "OUTOFMEMORY", _UserEmailEventNameData_OUTOFMEMORY)

def _UserEmailEventNameData_ADMINGENERATINGSTATICPAGES():
    return UserEmailEventNameData("Admin Generating Static Pages")

lazy_static(UserEmailEventNameData, "ADMINGENERATINGSTATICPAGES", _UserEmailEventNameData_ADMINGENERATINGSTATICPAGES)

def _UserEmailEventNameData_STOREERROROCCURRED():
    return UserEmailEventNameData("Store Error Occurred")

lazy_static(UserEmailEventNameData, "STOREERROROCCURRED", _UserEmailEventNameData_STOREERROROCCURRED)

def _UserEmailEventNameData_STOREOUTOFMEMORY():
    return UserEmailEventNameData("Store Out Of Memory Error")

lazy_static(UserEmailEventNameData, "STOREOUTOFMEMORY", _UserEmailEventNameData_STOREOUTOFMEMORY)

def _UserEmailEventNameData_STORECREATED():
    return UserEmailEventNameData("Store Created")

lazy_static(UserEmailEventNameData, "STORECREATED", _UserEmailEventNameData_STORECREATED)

def _UserEmailEventNameData_STOREOPENED():
    return UserEmailEventNameData("Store Opened")

lazy_static(UserEmailEventNameData, "STOREOPENED", _UserEmailEventNameData_STOREOPENED)

def _UserEmailEventNameData_STORECLOSED():
    return UserEmailEventNameData("Store Closed")

lazy_static(UserEmailEventNameData, "STORECLOSED", _UserEmailEventNameData_STORECLOSED)

def _UserEmailEventNameData_STOREGENERATINGSTATICPAGES():
    return UserEmailEventNameData("Store Generating Static Pages")

lazy_static(UserEmailEventNameData, "STOREGENERATINGSTATICPAGES", _UserEmailEventNameData_STOREGENERATINGSTATICPAGES)

def _UserEmailEventNameData_PRODUCTISOUT():
    return UserEmailEventNameData("Product Is Out")

lazy_static(UserEmailEventNameData, "PRODUCTISOUT", _UserEmailEventNameData_PRODUCTISOUT)

def _UserEmailEventNameData_PRODUCTISAVAILABLE():
    return UserEmailEventNameData("Product Is Available")

lazy_static(UserEmailEventNameData, "PRODUCTISAVAILABLE", _UserEmailEventNameData_PRODUCTISAVAILABLE)

def _UserEmailEventNameData_PRODUCTISOLD():
    return UserEmailEventNameData("Product Is Old")

lazy_static(UserEmailEventNameData, "PRODUCTISOLD", _UserEmailEventNameData_PRODUCTISOLD)

def _UserEmailEventNameData_PRODUCTISONSALE():
    return UserEmailEventNameData("Product Is On Sale")

lazy_static(UserEmailEventNameData, "PRODUCTISONSALE", _UserEmailEventNameData_PRODUCTISONSALE)

def _UserEmailEventNameData_PRODUCTSALEISOVER():
    return UserEmailEventNameData("Product Sale Is Over")

lazy_static(UserEmailEventNameData, "PRODUCTSALEISOVER", _UserEmailEventNameData_PRODUCTSALEISOVER)

def _UserEmailEventNameData_ORDERPREPROCESSING():
    from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
    return UserEmailEventNameData(OrderHistoryData.PREPROCESSING)

lazy_static(UserEmailEventNameData, "ORDERPREPROCESSING", _UserEmailEventNameData_ORDERPREPROCESSING)

def _UserEmailEventNameData_ORDERPROCESSING():
    from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
    return UserEmailEventNameData(OrderHistoryData.PROCESSING)

lazy_static(UserEmailEventNameData, "ORDERPROCESSING", _UserEmailEventNameData_ORDERPROCESSING)

def _UserEmailEventNameData_ORDERCANCELLED():
    from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
    return UserEmailEventNameData(OrderHistoryData.CANCELLED)

lazy_static(UserEmailEventNameData, "ORDERCANCELLED", _UserEmailEventNameData_ORDERCANCELLED)

def _UserEmailEventNameData_ORDERPARTIALLYSHIPPED():
    from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
    return UserEmailEventNameData(OrderHistoryData.PARTIALLYSHIPPED)

lazy_static(UserEmailEventNameData, "ORDERPARTIALLYSHIPPED", _UserEmailEventNameData_ORDERPARTIALLYSHIPPED)

def _UserEmailEventNameData_ORDERSHIPPED():
    from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
    return UserEmailEventNameData(OrderHistoryData.SHIPPED)

lazy_static(UserEmailEventNameData, "ORDERSHIPPED", _UserEmailEventNameData_ORDERSHIPPED)

def _UserEmailEventNameData_QUOTEREQUEST():
    return UserEmailEventNameData("Quote Request")

lazy_static(UserEmailEventNameData, "QUOTEREQUEST", _UserEmailEventNameData_QUOTEREQUEST)

def _UserEmailEventNameData_NEWPASSWORD():
    return UserEmailEventNameData("New Password")

lazy_static(UserEmailEventNameData, "NEWPASSWORD", _UserEmailEventNameData_NEWPASSWORD)

