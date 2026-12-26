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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Calendar import Calendar
from ab.admin.taghelpers.ModifyTable import ModifyTable


@java_inherited_overloads
class PermissionItemsRequestHelper(ModifyTable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("id", None)
        vars(self).setdefault("enabled", None)
        vars(self).setdefault("number", None)
        vars(self).setdefault("who", None)
        vars(self).setdefault("what", None)
        vars(self).setdefault("type_", None)
        vars(self).setdefault("remoteAddr", None)
        vars(self).setdefault("startTime", None)
        vars(self).setdefault("endTime", None)
        vars(self).setdefault("price", None)
        vars(self).setdefault("timeEntered", None)
        vars(self).setdefault("lastModified", None)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        if "request" not in vars(self): self.request = None
        if "id" not in vars(self): self.id = None
        if "enabled" not in vars(self): self.enabled = None
        if "number" not in vars(self): self.number = None
        if "who" not in vars(self): self.who = None
        if "what" not in vars(self): self.what = None
        if "type_" not in vars(self): self.type_ = None
        if "remoteAddr" not in vars(self): self.remoteAddr = None
        if "startTime" not in vars(self): self.startTime = None
        if "endTime" not in vars(self): self.endTime = None
        if "price" not in vars(self): self.price = None
        if "timeEntered" not in vars(self): self.timeEntered = None
        if "lastModified" not in vars(self): self.lastModified = None
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def __init__(self, hashMap, pageContext):
        PermissionItemsRequestHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        super(PermissionItemsRequestHelper, self).__init__()
        PermissionItemsRequestHelper._init_fields(self)
        self.request = pageContext.getRequest()
        self.getFormData()
    

    def getFormData(self):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.item.permission.PermissionItemData import PermissionItemData
        self.id = self.request.getParameter(self.basicItemData.ID)
        self.number = self.request.getParameter(self.basicItemData.NUMBER)
        self.enabled = self.request.getParameter(EntryData.getInstance().ENABLE)
        self.who = self.request.getParameter(PermissionItemData.WHO)
        self.what = self.request.getParameter(PermissionItemData.WHAT)
        self.type_ = self.request.getParameter(PermissionItemData.TYPE)
        self.remoteAddr = self.request.getParameter(PermissionItemData.REMOTE_ADDR)
        self.startTime = self.request.getParameter(PermissionItemData.START_TIME)
        self.endTime = self.request.getParameter(PermissionItemData.END_TIME)
        self.price = self.request.getParameter(self.basicItemData.PRICE)
        self.timeEntered = self.request.getParameter(EntryData.getInstance().TIMECREATED)
        self.lastModified = self.request.getParameter(EntryData.getInstance().LASTMODIFIED)
    

    def getHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.item.permission.PermissionItemData import PermissionItemData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        values = StdUtil.getInstance().createHashMap()
        values.put(self.basicItemData.ID, self.id)
        values.put(self.basicItemData.NUMBER, self.number)
        values.put(EntryData.getInstance().ENABLE, self.enabled)
        values.put(PermissionItemData.WHO, self.who)
        values.put(PermissionItemData.WHAT, self.what)
        values.put(PermissionItemData.TYPE, self.type_)
        values.put(PermissionItemData.REMOTE_ADDR, self.remoteAddr)
        values.put(PermissionItemData.START_TIME, self.startTime)
        values.put(PermissionItemData.END_TIME, self.endTime)
        values.put(self.basicItemData.PRICE, self.price)
        calendar = Calendar.getInstance()
        time = java_new_string(unicode(int(calendar.getTimeInMillis())))
        values.put(EntryData.getInstance().LASTMODIFIED, time)
        return values
    

    def insert(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.permissions.PermissionItemsEntityFactory import PermissionItemsEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            calendar = Calendar.getInstance()
            time = java_new_string(unicode(int(calendar.getTimeInMillis())))
            values = BasicArrayListD()
            values.add(self.id)
            values.add(self.number)
            values.add(self.enabled)
            values.add(self.who)
            values.add(self.what)
            values.add(self.type_)
            values.add(self.remoteAddr)
            values.add(self.startTime)
            values.add(self.endTime)
            values.add(self.price)
            values.add(time)
            values.add(time)
            PermissionItemsEntityFactory.getInstance().getPermissionItemsEntityInstance().insert(values)
            success = "Successfully inserted " + (self.id if self.id is not None else "null") + " into items table"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "insert()")
            return success
        except Exception as e:
            error = "Failed to insert " + (self.id if self.id is not None else "null") + " into items table"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "inserts()", e)
            return error
    

    def delete(self):
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.permissions.PermissionItemsEntityFactory import PermissionItemsEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            PermissionItemsEntityFactory.getInstance().getPermissionItemsEntityInstance().delete(self.id)
            success = "Successfully deleted"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "delete()")
            return success
        except Exception as e:
            error = "Failed to delete"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "delete()", e)
            return error
    

    def update(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.permissions.PermissionItemsEntityFactory import PermissionItemsEntityFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Update Pricing Successful"
            values = self.getHashMap()
            PermissionItemsEntityFactory.getInstance().getPermissionItemsEntityInstance().update(values)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(unicode(StringMaker().append(self.id).append(CommonSeps.getInstance().SPACE).append(success)), self, "update()")
            return success
        except Exception as e:
            error = "Failed to update: " + (self.id if self.id is not None else "null")
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "update()", e)
            return error
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.permission.PermissionItemData import PermissionItemData
# from org.allbinary.data.tables.user.commerce.inventory.item.permissions.PermissionItemsEntityFactory import PermissionItemsEntityFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


