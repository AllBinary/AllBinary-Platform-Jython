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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.taghelpers.Table import Table


@java_inherited_overloads
class BillingAddressHelper(Table):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("stringUtil", None)
        vars(self).setdefault("weblisketSession", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("userName", None)
        vars(self).setdefault("streetAddress", None)
        vars(self).setdefault("portion", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil = LogUtil.getInstance()
        self.stringUtil = StringUtil.getInstance()
        if "weblisketSession" not in vars(self): self.weblisketSession = None
        if "request" not in vars(self): self.request = None
        if "userName" not in vars(self): self.userName = None
        if "streetAddress" not in vars(self): self.streetAddress = None
        if "portion" not in vars(self): self.portion = None
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def __init__(self, hashMap, pageContext):
        BillingAddressHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.installer.Portion import Portion
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        super(BillingAddressHelper, self).__init__()
        BillingAddressHelper._init_fields(self)
        self.request = pageContext.getRequest()
        self.weblisketSession = WeblisketSession(hashMap, pageContext)
        self.portion = Portion(hashMap)
        self.getAddressForm()
    

    def getAddressForm(self):
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
        self.userName = self.request.getParameter(UserData.USERNAME)
        if self.userName is None:
            self.userName = self.request.getParameter(WeblisketSessionData.REMOVABLEUSERNAME)
        self.streetAddress = StreetAddress(self.request)
    

    def drop(self):
        from ab.org.allbinary.data.tables.user.address.billing.BillingAddressesEntity import BillingAddressesEntity
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = BillingAddressesEntity(self.stringUtil.EMPTY_STRING).drop()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, self.commonStrings.DROP)
            return success
        except Exception as e:
            error = "Failed to drop Admin table"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.DROP, e)
            return error
    

    def create(self):
        from ab.org.allbinary.data.tables.user.address.billing.BillingAddressesEntity import BillingAddressesEntity
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = BillingAddressesEntity(self.stringUtil.EMPTY_STRING).createTable()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "create()")
            return success
        except Exception as e:
            error = "Failed to create user table"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "create()", e)
            return error
    

    def restore(self):
        from ab.org.allbinary.data.tables.user.address.billing.BillingAddressesEntity import BillingAddressesEntity
        from ab.org.allbinary.logic.communication.sql.AbSqlTableUtil import AbSqlTableUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Restore Successful"
            billingAddressesEntity = BillingAddressesEntity(StringUtil.getInstance().EMPTY_STRING)
            result = AbSqlTableUtil.getInstance().restoreTable(billingAddressesEntity, self.portion)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "restore()")
            return result
        except Exception as e:
            error = "Failed to restore backup"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "restore()", e)
            return error
    

    def backup(self):
        from ab.org.allbinary.data.tables.user.address.billing.BillingAddressesEntity import BillingAddressesEntity
        from ab.org.allbinary.logic.communication.sql.AbSqlTableUtil import AbSqlTableUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Backup Successful"
            result = AbSqlTableUtil.getInstance().backupTable(BillingAddressesEntity(StringUtil.getInstance().EMPTY_STRING))
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "backup()")
            return result
        except Exception as e:
            error = "Failed to make backup"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "backup()", e)
            return error
    

    def insert(self):
        from ab.org.allbinary.data.tables.user.address.billing.BillingAddressesEntityFactory import BillingAddressesEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Successfully Added Billing Address"
            BillingAddressesEntityFactory.getInstance().getInstance(self.weblisketSession.getUserName()).add(self.streetAddress)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "add()")
            return success
        except Exception as e:
            error = "Failed to add Billing Address"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "add()", e)
            return error
    

    def update(self):
        from ab.org.allbinary.data.tables.user.address.billing.BillingAddressesEntityFactory import BillingAddressesEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Successfully Updated Billing Address"
            BillingAddressesEntityFactory.getInstance().getInstance(self.weblisketSession.getUserName()).update(self.streetAddress)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF("Successfull update of a user Billing Address table", self, "update()")
            return success
        except Exception as e:
            error = "Failed update of a User Billing Address Table"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "update()", e)
            return error
    

    def setToShippingAddress(self):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.data.tables.user.address.shipping.ShippingAddressesEntityFactory import ShippingAddressesEntityFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            shippingAddressesEntityFactory = ShippingAddressesEntityFactory.getInstance()
            streetAddress = shippingAddressesEntityFactory.getInstance(self.weblisketSession.getUserName()).getDefault()
            if streetAddress is not None:
                shippingAddressesEntityFactory.getInstance(self.weblisketSession.getUserName()).add(streetAddress)
            else:
                return "No Shipping Address"
            return StringUtil.getInstance().EMPTY_STRING
        except Exception as e:
            error = "Failed to Set Billing address to Shipping Address"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "setToShippingAddress()", e)
            return error
    

    def delete(self):
        from ab.org.allbinary.data.tables.user.address.billing.BillingAddressesEntityFactory import BillingAddressesEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Successfully Removed Billing Address"
            BillingAddressesEntityFactory.getInstance().getInstance(self.weblisketSession.getUserName()).remove(int(self.streetAddress.getId()))
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "delete()")
            return success
        except Exception as e:
            error = "Failed to remove Billing Address"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "delete()", e)
            return error
    

    def set(self):
        from ab.org.allbinary.data.tables.user.address.billing.BillingAddressesEntityFactory import BillingAddressesEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Successfully Set Billing Address"
            BillingAddressesEntityFactory.getInstance().getInstance(self.weblisketSession.getUserName()).setDefault(self.streetAddress.getId())
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "set()")
            return success
        except Exception as e:
            error = "Failed to set billing Address"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "set()", e)
            return error
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.installer.Portion import Portion
# from org.allbinary.business.user.UserData import UserData
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.data.tables.user.address.billing.BillingAddressesEntity import BillingAddressesEntity
# from org.allbinary.data.tables.user.address.billing.BillingAddressesEntityFactory import BillingAddressesEntityFactory
# from org.allbinary.data.tables.user.address.shipping.ShippingAddressesEntityFactory import ShippingAddressesEntityFactory
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionData import WeblisketSessionData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.sql.AbSqlTableUtil import AbSqlTableUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


