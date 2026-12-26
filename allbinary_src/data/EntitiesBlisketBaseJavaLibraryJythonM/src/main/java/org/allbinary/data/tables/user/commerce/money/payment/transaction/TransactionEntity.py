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
from ab.org.allbinary.data.tables.user.commerce.money.payment.transaction.TransactionEntityInterface import TransactionEntityInterface


@java_inherited_overloads
class TransactionEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, TransactionEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tableName = "vtrans"
    

    def __init__(self):
        TransactionEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        super(TransactionEntity, self).__init__(UserDbInitInfo())
        TransactionEntity._init_fields(self)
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
            java_super_call(super(TransactionEntity, self), "deleteWhere", whereHashMap)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "remove")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "remove", e)
    

    @java_hints(userName="str", orderNumber="str", paymentTransactionInterface="PaymentTransactionInterface")
    def add(self, userName, orderNumber, paymentTransactionInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterface import PaymentTransactionInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            values = BasicArrayListD()
            values.add(orderNumber)
            values.add(userName)
            values.addAllList(paymentTransactionInterface.toVector())
            calendar = Calendar.getInstance()
            time = java_new_string(unicode(int(calendar.getTimeInMillis())))
            values.add(time)
            values.add(time)
            java_super_call(super(TransactionEntity, self), "insert", values)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "add")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "add", e)
    

    def createTableStatement(self):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        paymentTransactionKeysFactory = PaymentTransactionKeysFactory.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE)
        stringBuffer.append(self.tableName)
        stringBuffer.append(self.sqlStrings.START)
        stringBuffer.append(OrderData.ID).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(UserData.USERNAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.TRXTYPE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.TENDER)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.ACCT)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.EXPDATE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.AMT)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.AUTHCODE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.MICR)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.CHECKNUM)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.NAME)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.STREET)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.CITY)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.STATE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.ZIP)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.DL)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.EMAIL)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.COMMENT1)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.COMMENT2)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.ORIGID)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.PONUM)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.DESC)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.DESC1TO4)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.INVNUM)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SHIPTOZIP)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SWIPE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.TAXAMT)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.COMMCARD)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.DUTYAMT)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.FREIGHTAMT)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.ORDERDATE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.TAXEXEMPT)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.COUNTRYCODE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.CUSTCODE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.CVV2)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.ABA)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.ACCTTYPE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.DISCOUNT)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.FIRSTNAME)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.LASTNAME)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SHIPFROMZIP)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.PRENOTE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.CHKTYPE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.DOB)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.PHONENUM)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SS)).append(" VARCHAR(30) NOT NULL,").append(unicode(paymentTransactionKeysFactory.COMPANYNAME)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.COUNTRY)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SHIPTOCITY)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SHIPTOFIRSTNAME)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SHIPTOLASTNAME)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SHIPTOSTATE)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SHIPTOSTREET)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SPECIAL1)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SPECIAL2)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(unicode(paymentTransactionKeysFactory.SPECIAL3)).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(EntryData.getInstance().LASTMODIFIED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(EntryData.getInstance().TIMECREATED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.sqlStrings.PRIMARY_KEY).append(OrderData.ID).append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(TransactionEntity, self), "createTable", self.createTableStatement())
    

    def dropTable(self):
        return java_super_call(super(TransactionEntity, self), "dropTable")
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
# from org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterface import PaymentTransactionInterface
# from org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionKeysFactory import PaymentTransactionKeysFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


