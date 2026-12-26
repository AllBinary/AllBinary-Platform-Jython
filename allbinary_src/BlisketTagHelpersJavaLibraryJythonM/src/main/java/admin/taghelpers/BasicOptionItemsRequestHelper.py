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
class BasicOptionItemsRequestHelper(ModifyTable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("id", None)
        vars(self).setdefault("optionOneTitle", None)
        vars(self).setdefault("defaultOptionItem", None)
        vars(self).setdefault("defaultOptionValue", None)
        vars(self).setdefault("optionItem", None)
        vars(self).setdefault("optionValue", None)
        vars(self).setdefault("timeEntered", None)
        vars(self).setdefault("lastModified", None)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        if "request" not in vars(self): self.request = None
        if "id" not in vars(self): self.id = None
        if "optionOneTitle" not in vars(self): self.optionOneTitle = None
        if "defaultOptionItem" not in vars(self): self.defaultOptionItem = None
        if "defaultOptionValue" not in vars(self): self.defaultOptionValue = None
        if "optionItem" not in vars(self): self.optionItem = None
        if "optionValue" not in vars(self): self.optionValue = None
        if "timeEntered" not in vars(self): self.timeEntered = None
        if "lastModified" not in vars(self): self.lastModified = None
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def __init__(self, hashMap, pageContext):
        BasicOptionItemsRequestHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        super(BasicOptionItemsRequestHelper, self).__init__()
        BasicOptionItemsRequestHelper._init_fields(self)
        self.request = pageContext.getRequest()
        self.getFormData()
    

    def getFormData(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.item.option.BasicOptionItemData import BasicOptionItemData
        self.optionItem = BasicArrayListD()
        self.optionValue = BasicArrayListD()
        self.id = self.request.getParameter(self.basicItemData.ID)
        self.optionOneTitle = self.request.getParameter(BasicOptionItemData.OPTION_ONE_TITLE)
        self.defaultOptionItem = self.request.getParameter(BasicOptionItemData.DEFAULT_OPTION_ITEM)
        self.defaultOptionValue = self.request.getParameter(BasicOptionItemData.DEFAULT_OPTION_VALUE)
        self.optionItem.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_ONE_ITEM))
        self.optionValue.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_ONE_VALUE))
        self.optionItem.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_TWO_ITEM))
        self.optionValue.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_TWO_VALUE))
        self.optionItem.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_THREE_ITEM))
        self.optionValue.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_THREE_VALUE))
        self.optionItem.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_FOUR_ITEM))
        self.optionValue.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_FOUR_VALUE))
        self.optionItem.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_FIVE_ITEM))
        self.optionValue.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_FIVE_VALUE))
        self.optionItem.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_SIX_ITEM))
        self.optionValue.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_SIX_VALUE))
        self.optionItem.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_SEVEN_ITEM))
        self.optionValue.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_SEVEN_VALUE))
        self.optionItem.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_EIGHT_ITEM))
        self.optionValue.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_EIGHT_VALUE))
        self.optionItem.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_NINE_ITEM))
        self.optionValue.add(self.request.getParameter(BasicOptionItemData.OPTION_ONE_NINE_VALUE))
        self.timeEntered = self.request.getParameter(EntryData.getInstance().TIMECREATED)
        self.lastModified = self.request.getParameter(EntryData.getInstance().LASTMODIFIED)
    

    def getHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.item.option.BasicOptionItemData import BasicOptionItemData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        values = StdUtil.getInstance().createHashMap()
        values.put(self.basicItemData.ID, self.id)
        values.put(BasicOptionItemData.OPTION_ONE_ONE_ITEM, self.optionItem.get(0))
        values.put(BasicOptionItemData.OPTION_ONE_ONE_VALUE, self.optionValue.get(0))
        values.put(BasicOptionItemData.OPTION_ONE_TWO_ITEM, self.optionItem.get(1))
        values.put(BasicOptionItemData.OPTION_ONE_TWO_VALUE, self.optionValue.get(1))
        values.put(BasicOptionItemData.OPTION_ONE_THREE_ITEM, self.optionItem.get(2))
        values.put(BasicOptionItemData.OPTION_ONE_THREE_VALUE, self.optionValue.get(2))
        values.put(BasicOptionItemData.OPTION_ONE_FOUR_ITEM, self.optionItem.get(3))
        values.put(BasicOptionItemData.OPTION_ONE_FOUR_VALUE, self.optionValue.get(3))
        values.put(BasicOptionItemData.OPTION_ONE_FIVE_ITEM, self.optionItem.get(4))
        values.put(BasicOptionItemData.OPTION_ONE_FIVE_VALUE, self.optionValue.get(4))
        values.put(BasicOptionItemData.OPTION_ONE_SIX_ITEM, self.optionItem.get(5))
        values.put(BasicOptionItemData.OPTION_ONE_SIX_VALUE, self.optionValue.get(5))
        values.put(BasicOptionItemData.OPTION_ONE_SEVEN_ITEM, self.optionItem.get(6))
        values.put(BasicOptionItemData.OPTION_ONE_SEVEN_VALUE, self.optionValue.get(6))
        values.put(BasicOptionItemData.OPTION_ONE_EIGHT_ITEM, self.optionItem.get(7))
        values.put(BasicOptionItemData.OPTION_ONE_EIGHT_VALUE, self.optionValue.get(7))
        values.put(BasicOptionItemData.OPTION_ONE_NINE_ITEM, self.optionItem.get(8))
        values.put(BasicOptionItemData.OPTION_ONE_NINE_VALUE, self.optionValue.get(8))
        calendar = Calendar.getInstance()
        time = java_new_string(unicode(int(calendar.getTimeInMillis())))
        values.put(EntryData.getInstance().LASTMODIFIED, time)
        return values
    

    def insert(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.options.BasicOptionItemsEntityFactory import BasicOptionItemsEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            calendar = Calendar.getInstance()
            time = java_new_string(unicode(int(calendar.getTimeInMillis())))
            values = BasicArrayListD()
            values.add(self.id)
            size = self.optionValue.size()
            for index in range(0, size):
                values.add(self.optionValue.get(index))
                values.add(self.optionItem.get(index))
            values.add(time)
            values.add(time)
            BasicOptionItemsEntityFactory.getInstance().getBasicOptionItemsEntityInstance().insert(values)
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
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.options.BasicOptionItemsEntityFactory import BasicOptionItemsEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            BasicOptionItemsEntityFactory.getInstance().getBasicOptionItemsEntityInstance().delete(self.id)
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
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.options.BasicOptionItemsEntityFactory import BasicOptionItemsEntityFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Update Pricing Successful"
            values = self.getHashMap()
            BasicOptionItemsEntityFactory.getInstance().getBasicOptionItemsEntityInstance().update(values)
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
# from org.allbinary.business.user.commerce.inventory.item.option.BasicOptionItemData import BasicOptionItemData
# from org.allbinary.data.tables.user.commerce.inventory.item.options.BasicOptionItemsEntityFactory import BasicOptionItemsEntityFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


