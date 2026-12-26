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
# package org.allbinary.data.tables.user.commerce.money.payment.transaction

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.user.commerce.money.payment.transaction.TransactionResultEntityInterface import TransactionResultEntityInterface


@java_inherited_overloads
class TransactionResultEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, TransactionResultEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tableName = "vresults"
    

    def __init__(self):
        TransactionResultEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        super(TransactionResultEntity, self).__init__(UserDbInitInfo())
        TransactionResultEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    @java_hints(userName="str", orderNumber="str")
    def remove(self, userName, orderNumber):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            whereHashMap = StdUtil.getInstance().createHashMap()
            whereHashMap.put(OrderData.ID, orderNumber)
            whereHashMap.put(UserData.USERNAME, userName)
            java_super_call(super(TransactionResultEntity, self), "deleteWhere", whereHashMap)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "remove")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "remove", e)
    

    @java_hints(userName="str", orderNumber="str", transactionResultInterface="TransactionResultInterface")
    def add(self, userName, orderNumber, transactionResultInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.TransactionResultInterface import TransactionResultInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            values = BasicArrayListD()
            values.add(orderNumber)
            values.add(userName)
            values.addAllList(transactionResultInterface.getValues())
            calendar = Calendar.getInstance()
            time = unicode(int(calendar.getTimeInMillis()))
            values.add(time)
            values.add(time)
            java_super_call(super(TransactionResultEntity, self), "insert", values)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "add")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "add", e)
    

    @java_hints(orderNumber="str")
    def getTransactionResultInterface(self, orderNumber):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.TransactionResult import TransactionResult
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.TransactionResultInterface import TransactionResultInterface
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            resultHashMap = StdUtil.getInstance().createHashMap()
            updateKeyAndValue = StdUtil.getInstance().createHashMap()
            updateKeyAndValue.put(OrderData.ID, orderNumber)
            resultHashMap = java_super_call(super(TransactionResultEntity, self), "getRow", updateKeyAndValue)
            if resultHashMap is not None:
                transactionResult = TransactionResult(resultHashMap)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF(self.commonStrings.SUCCESS, self, "getTransactionResultInterface")
                return transactionResult
            else:
                return None
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "getTransactionResultInterface", e)
            return None
    

    def createTableStatement(self):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        paymentTransactionKeysFactory = PaymentTransactionKeysFactory.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE).append(self.tableName).append(self.sqlStrings.START).append(OrderData.ID).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(UserData.USERNAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(paymentTransactionKeysFactory.RESULT)).append(self.sqlTypeStrings.MAX_INT_NOT_NULL).append(unicode(paymentTransactionKeysFactory.PNREF)).append(self.sqlTypeStrings.TWELVE_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(paymentTransactionKeysFactory.RESPMSG)).append(self.sqlTypeStrings.BLOB_NOT_NULL).append(unicode(paymentTransactionKeysFactory.AUTHCODE)).append(self.sqlTypeStrings.SIX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.AVSADDR)).append(self.sqlTypeStrings.ONE_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(paymentTransactionKeysFactory.AVSZIP)).append(self.sqlTypeStrings.ONE_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.ORIGRESULT)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.STATUS)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(paymentTransactionKeysFactory.FRAUDCODE)).append(self.sqlTypeStrings.TWO_INT_NOT_NULL)
        stringBuffer.append(unicode(paymentTransactionKeysFactory.FRAUDMSG)).append(self.sqlTypeStrings.MAX_INT_NOT_NULL)
        stringBuffer.append(unicode(paymentTransactionKeysFactory.ERRCODE)).append(self.sqlTypeStrings.MAX_INT_NOT_NULL)
        stringBuffer.append(unicode(paymentTransactionKeysFactory.SCORE)).append(self.sqlTypeStrings.THREE_INT_NOT_NULL)
        stringBuffer.append(unicode(paymentTransactionKeysFactory.REASON1)).append(self.sqlTypeStrings.FOUR_INT_NOT_NULL).append(unicode(paymentTransactionKeysFactory.REASON2)).append(self.sqlTypeStrings.FOUR_INT_NOT_NULL).append(unicode(paymentTransactionKeysFactory.REASON3))
        stringBuffer.append(self.sqlTypeStrings.FOUR_INT_NOT_NULL).append(unicode(paymentTransactionKeysFactory.EXCEPTION1)).append(self.sqlTypeStrings.FOUR_INT_NOT_NULL).append(unicode(paymentTransactionKeysFactory.EXCEPTION2)).append(self.sqlTypeStrings.FOUR_INT_NOT_NULL).append(unicode(paymentTransactionKeysFactory.EXCEPTION3)).append(self.sqlTypeStrings.FOUR_INT_NOT_NULL).append(unicode(paymentTransactionKeysFactory.EXCEPTION4)).append(self.sqlTypeStrings.FOUR_INT_NOT_NULL).append(unicode(paymentTransactionKeysFactory.EXCEPTION5)).append(self.sqlTypeStrings.FOUR_INT_NOT_NULL).append(unicode(paymentTransactionKeysFactory.EXCEPTION6)).append(self.sqlTypeStrings.FOUR_INT_NOT_NULL).append(unicode(paymentTransactionKeysFactory.EXCEPTION7)).append(self.sqlTypeStrings.FOUR_INT_NOT_NULL).append(EntryData.getInstance().LASTMODIFIED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(EntryData.getInstance().TIMECREATED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.sqlStrings.PRIMARY_KEY).append(OrderData.ID).append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(TransactionResultEntity, self), "createTable", self.createTableStatement())
    

    def dropTable(self):
        return java_super_call(super(TransactionResultEntity, self), "dropTable")
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
# from org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
# from org.allbinary.business.user.commerce.money.payment.gateway.transaction.TransactionResult import TransactionResult
# from org.allbinary.business.user.commerce.money.payment.gateway.transaction.TransactionResultInterface import TransactionResultInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


