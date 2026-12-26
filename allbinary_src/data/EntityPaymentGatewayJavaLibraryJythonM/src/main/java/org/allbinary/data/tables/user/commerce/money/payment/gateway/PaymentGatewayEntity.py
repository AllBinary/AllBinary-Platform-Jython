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
# package org.allbinary.data.tables.user.commerce.money.payment.gateway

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
from ab.org.allbinary.data.tables.user.commerce.money.payment.gateway.PaymentGatewayEntityInterface import PaymentGatewayEntityInterface


@java_inherited_overloads
class PaymentGatewayEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, PaymentGatewayEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tableName = "paymentgateways"
    

    def __init__(self):
        PaymentGatewayEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(PaymentGatewayEntity, self).__init__(UserDbInitInfo())
        PaymentGatewayEntity._init_fields(self)
        self.setTableName(self.tableName)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
            self.logUtil.putF(self.commonStrings.CONSTRUCTOR, self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(paymentGatewayInterface="PaymentGatewayInterface")
    def add(self, paymentGatewayInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayEncryptedMapping import PaymentGatewayEncryptedMapping
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterface import PaymentGatewayInterface
        from ab.org.allbinary.data.generator.PaymentGatewayIdGenerator import PaymentGatewayIdGenerator
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.START, self, "add")
            vector = BasicArrayListD()
            vector.add(PaymentGatewayIdGenerator().getNext())
            vector.addAllList(PaymentGatewayEncryptedMapping(paymentGatewayInterface).toVector())
            calendar = Calendar.getInstance()
            time = java_new_string(unicode(int(calendar.getTimeInMillis())))
            vector.add(time)
            vector.add(time)
            java_super_call(super(PaymentGatewayEntity, self), "insert", vector)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.END, self, "add")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "add", e)
    

    @java_hints(paymentGatewayInterface="PaymentGatewayInterface")
    def update(self, paymentGatewayInterface):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayEncryptedMapping import PaymentGatewayEncryptedMapping
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterface import PaymentGatewayInterface
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            calendar = Calendar.getInstance()
            time = java_new_string(unicode(int(calendar.getTimeInMillis())))
            paymentGatewayInterface.setLastModified(time)
            whereKeyValuePairs = StdUtil.getInstance().createHashMap()
            whereKeyValuePairs.put(StoreFrontData.getInstance().NAME, paymentGatewayInterface.getStoreName())
            whereKeyValuePairs.put(unicode(PaymentGatewayData.NAME), paymentGatewayInterface.getName())
            if whereKeyValuePairs.get(EntryData.getInstance().TIMECREATED) is not None:
                raise Exception("Don't update TimeCreated for update")
            updateHashMap = PaymentGatewayEncryptedMapping(paymentGatewayInterface).toHashMap()
            java_super_call(super(PaymentGatewayEntity, self), "updateWhere", whereKeyValuePairs, updateHashMap)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "update")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "update", e)
    

    @java_hints(storeName="str", paymentType="BasicPaymentType")
    def getPaymentGatewayInterface(self, storeName, paymentType):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterface import PaymentGatewayInterface
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterfaceFactory import PaymentGatewayInterfaceFactory
        from ab.org.allbinary.business.user.commerce.money.payment.types.BasicPaymentType import BasicPaymentType
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            paymentGatewayHashMap = StdUtil.getInstance().createHashMap()
            whereKeyAndValue = StdUtil.getInstance().createHashMap()
            whereKeyAndValue.put(StoreFrontData.getInstance().NAME, storeName)
            whereKeyAndValue.put(unicode(PaymentGatewayData.NAME), paymentType.getName())
            paymentGatewayHashMap = java_super_call(super(PaymentGatewayEntity, self), "getRow", whereKeyAndValue)
            if paymentGatewayHashMap is not None:
                userName = paymentGatewayHashMap.get(UserData.USERNAME)
                password = paymentGatewayHashMap.get(UserData.PASSWORD)
                special1 = paymentGatewayHashMap.get(unicode(PaymentGatewayData.SPECIAL1))
                special2 = paymentGatewayHashMap.get(unicode(PaymentGatewayData.SPECIAL2))
                special3 = paymentGatewayHashMap.get(unicode(PaymentGatewayData.SPECIAL3))
                special4 = paymentGatewayHashMap.get(unicode(PaymentGatewayData.SPECIAL4))
                special5 = paymentGatewayHashMap.get(unicode(PaymentGatewayData.SPECIAL5))
                special6 = paymentGatewayHashMap.get(unicode(PaymentGatewayData.SPECIAL6))
                special7 = paymentGatewayHashMap.get(unicode(PaymentGatewayData.SPECIAL7))
                special8 = paymentGatewayHashMap.get(unicode(PaymentGatewayData.SPECIAL8))
                special9 = paymentGatewayHashMap.get(unicode(PaymentGatewayData.SPECIAL9))
                superCrypt = SuperCrypt(PaymentGatewayData.CRYPTNUM)
                paymentGatewayHashMap.put(UserData.USERNAME, superCrypt.decrypt(userName))
                paymentGatewayHashMap.put(UserData.PASSWORD, superCrypt.decrypt(password))
                paymentGatewayHashMap.put(unicode(PaymentGatewayData.SPECIAL1), superCrypt.decrypt(special1))
                paymentGatewayHashMap.put(unicode(PaymentGatewayData.SPECIAL2), superCrypt.decrypt(special2))
                paymentGatewayHashMap.put(unicode(PaymentGatewayData.SPECIAL3), superCrypt.decrypt(special3))
                paymentGatewayHashMap.put(unicode(PaymentGatewayData.SPECIAL4), superCrypt.decrypt(special4))
                paymentGatewayHashMap.put(unicode(PaymentGatewayData.SPECIAL5), superCrypt.decrypt(special5))
                paymentGatewayHashMap.put(unicode(PaymentGatewayData.SPECIAL6), superCrypt.decrypt(special6))
                paymentGatewayHashMap.put(unicode(PaymentGatewayData.SPECIAL7), superCrypt.decrypt(special7))
                paymentGatewayHashMap.put(unicode(PaymentGatewayData.SPECIAL8), superCrypt.decrypt(special8))
                paymentGatewayHashMap.put(unicode(PaymentGatewayData.SPECIAL9), superCrypt.decrypt(special9))
                paymentGatewayInterface = PaymentGatewayInterfaceFactory().getInstance(paymentGatewayHashMap)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF(self.commonStrings.SUCCESS, self, "getPaymentGatewayInterface()")
                return paymentGatewayInterface
            else:
                return PaymentGatewayInterfaceFactory().getInstance(paymentType)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put("Command Failed for paymentType: " + (_js if [_js for _js in (paymentType.getName(),)][0] is not None else "null"), self, "getPaymentGatewayInterface", e)
            return None
    

    @java_hints(storeName="str")
    def findPaymentTypeVectorByStore(self, storeName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.org.allbinary.business.user.commerce.money.payment.types.BasicPaymentType import BasicPaymentType
        from ab.org.allbinary.business.user.commerce.money.payment.types.BasicPaymentTypeUtil import BasicPaymentTypeUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            paymentGatewayNameVector = BasicArrayListD()
            paymentGatewayNameVector = java_super_call(super(PaymentGatewayEntity, self), "getColumnWhere", unicode(PaymentGatewayData.NAME), StoreFrontData.getInstance().NAME, storeName)
            if paymentGatewayNameVector is not None:
                paymentGatewayVector = BasicArrayListD()
                size = paymentGatewayNameVector.size()
                for i in range(0, size):
                    paymentTypeString = paymentGatewayNameVector.get(i)
                    paymentType = BasicPaymentTypeUtil.getInstance().get(paymentTypeString)
                    paymentGatewayVector.add(paymentType)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                    self.logUtil.putF(self.commonStrings.SUCCESS, self, "findPaymentTypeVectorByStore()")
                return paymentGatewayVector
            else:
                return BasicArrayListD()
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "findPaymentTypeVectorByStore", e)
            return None
    

    @java_hints(storeName="str", paymentType="BasicPaymentType")
    def remove(self, storeName, paymentType):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.org.allbinary.business.user.commerce.money.payment.types.BasicPaymentType import BasicPaymentType
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            whereHashMap = StdUtil.getInstance().createHashMap()
            whereHashMap.put(StoreFrontData.getInstance().NAME, storeName)
            whereHashMap.put(unicode(PaymentGatewayData.NAME), paymentType.getName())
            java_super_call(super(PaymentGatewayEntity, self), "deleteWhere", whereHashMap)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, "remove")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "remove", e)
    

    def createTableStatement(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE)
        stringBuffer.append(self.tableName)
        stringBuffer.append(self.sqlStrings.START)
        stringBuffer.append(unicode(PaymentGatewayData.ID))
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_AUTO_INCREMENT_NOT_NULL)
        stringBuffer.append(EntryData.getInstance().ENABLE)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(StoreFrontData.getInstance().NAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.NAME))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(PaymentData.METHOD)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.MODE))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.TESTPROTOCOL))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.TESTSERVER))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.TESTPORT))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.TESTPATH))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SERVERPROTOCOL))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SERVER))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SERVERPORT))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SERVERPATH))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(UserData.USERNAME)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(UserData.PASSWORD)
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.TIMEOUT))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.PROXYPROTOCOL))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.PROXYSERVER))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.PROXYPORT))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.PROXYPATH))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.PROXYUSERNAME))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.PROXYPASSWORD))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.PROXYTIMEOUT))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SPECIAL1))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SPECIAL2))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SPECIAL3))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SPECIAL4))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SPECIAL5))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SPECIAL6))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SPECIAL7))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SPECIAL8))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(unicode(PaymentGatewayData.SPECIAL9))
        stringBuffer.append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL)
        stringBuffer.append(EntryData.getInstance().LASTMODIFIED)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(EntryData.getInstance().TIMECREATED)
        stringBuffer.append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL)
        stringBuffer.append(self.sqlStrings.PRIMARY_KEY)
        stringBuffer.append(unicode(PaymentGatewayData.ID))
        stringBuffer.append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        return java_super_call(super(PaymentGatewayEntity, self), "createTable", self.createTableStatement())
    

    def dropTable(self):
        return java_super_call(super(PaymentGatewayEntity, self), "dropTable")
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayEncryptedMapping import PaymentGatewayEncryptedMapping
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterface import PaymentGatewayInterface
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterfaceFactory import PaymentGatewayInterfaceFactory
# from org.allbinary.business.user.commerce.money.payment.types.BasicPaymentType import BasicPaymentType
# from org.allbinary.business.user.commerce.money.payment.types.BasicPaymentTypeUtil import BasicPaymentTypeUtil
# from org.allbinary.data.generator.PaymentGatewayIdGenerator import PaymentGatewayIdGenerator
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


