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
class BasicGroupItemsRequestHelper(ModifyTable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("id", None)
        vars(self).setdefault("itemOne", None)
        vars(self).setdefault("itemTwo", None)
        vars(self).setdefault("itemThree", None)
        vars(self).setdefault("itemFour", None)
        vars(self).setdefault("itemFive", None)
        vars(self).setdefault("itemSix", None)
        vars(self).setdefault("itemSeven", None)
        vars(self).setdefault("itemEight", None)
        vars(self).setdefault("itemNine", None)
        vars(self).setdefault("itemTen", None)
        vars(self).setdefault("timeEntered", None)
        vars(self).setdefault("lastModified", None)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        if "request" not in vars(self): self.request = None
        if "id" not in vars(self): self.id = None
        if "itemOne" not in vars(self): self.itemOne = None
        if "itemTwo" not in vars(self): self.itemTwo = None
        if "itemThree" not in vars(self): self.itemThree = None
        if "itemFour" not in vars(self): self.itemFour = None
        if "itemFive" not in vars(self): self.itemFive = None
        if "itemSix" not in vars(self): self.itemSix = None
        if "itemSeven" not in vars(self): self.itemSeven = None
        if "itemEight" not in vars(self): self.itemEight = None
        if "itemNine" not in vars(self): self.itemNine = None
        if "itemTen" not in vars(self): self.itemTen = None
        if "timeEntered" not in vars(self): self.timeEntered = None
        if "lastModified" not in vars(self): self.lastModified = None
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def __init__(self, hashMap, pageContext):
        BasicGroupItemsRequestHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        super(BasicGroupItemsRequestHelper, self).__init__()
        BasicGroupItemsRequestHelper._init_fields(self)
        self.request = pageContext.getRequest()
        self.getFormData()
    

    def getFormData(self):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.item.group.BasicGroupItemData import BasicGroupItemData
        self.id = self.request.getParameter(self.basicItemData.ID)
        self.itemOne = self.request.getParameter(BasicGroupItemData.ITEM_ONE)
        self.itemTwo = self.request.getParameter(BasicGroupItemData.ITEM_TWO)
        self.itemThree = self.request.getParameter(BasicGroupItemData.ITEM_THREE)
        self.itemFour = self.request.getParameter(BasicGroupItemData.ITEM_FOUR)
        self.itemFive = self.request.getParameter(BasicGroupItemData.ITEM_FIVE)
        self.itemSix = self.request.getParameter(BasicGroupItemData.ITEM_SIX)
        self.itemSeven = self.request.getParameter(BasicGroupItemData.ITEM_SEVEN)
        self.itemEight = self.request.getParameter(BasicGroupItemData.ITEM_EIGHT)
        self.itemNine = self.request.getParameter(BasicGroupItemData.ITEM_NINE)
        self.itemTen = self.request.getParameter(BasicGroupItemData.ITEM_TEN)
        self.timeEntered = self.request.getParameter(EntryData.getInstance().TIMECREATED)
        self.lastModified = self.request.getParameter(EntryData.getInstance().LASTMODIFIED)
    

    def getHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.item.group.BasicGroupItemData import BasicGroupItemData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        values = StdUtil.getInstance().createHashMap()
        values.put(self.basicItemData.ID, self.id)
        values.put(BasicGroupItemData.ITEM_ONE, self.itemOne)
        values.put(BasicGroupItemData.ITEM_TWO, self.itemTwo)
        values.put(BasicGroupItemData.ITEM_THREE, self.itemThree)
        values.put(BasicGroupItemData.ITEM_FOUR, self.itemFour)
        values.put(BasicGroupItemData.ITEM_FIVE, self.itemFive)
        values.put(BasicGroupItemData.ITEM_SIX, self.itemSix)
        values.put(BasicGroupItemData.ITEM_SEVEN, self.itemSeven)
        values.put(BasicGroupItemData.ITEM_EIGHT, self.itemEight)
        values.put(BasicGroupItemData.ITEM_NINE, self.itemNine)
        values.put(BasicGroupItemData.ITEM_TEN, self.itemTen)
        calendar = Calendar.getInstance()
        time = java_new_string(unicode(int(calendar.getTimeInMillis())))
        values.put(EntryData.getInstance().LASTMODIFIED, time)
        return values
    

    def insert(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.groups.BasicGroupItemsEntityFactory import BasicGroupItemsEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            calendar = Calendar.getInstance()
            time = java_new_string(unicode(int(calendar.getTimeInMillis())))
            values = BasicArrayListD()
            values.add(self.id)
            values.add(self.itemOne)
            values.add(self.itemTwo)
            values.add(self.itemThree)
            values.add(self.itemFour)
            values.add(self.itemFive)
            values.add(self.itemSix)
            values.add(self.itemSeven)
            values.add(self.itemEight)
            values.add(self.itemNine)
            values.add(self.itemTen)
            values.add(time)
            values.add(time)
            BasicGroupItemsEntityFactory.getInstance().getBasicGroupItemsEntityInstance().insert(values)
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
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.groups.BasicGroupItemsEntityFactory import BasicGroupItemsEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            BasicGroupItemsEntityFactory.getInstance().getBasicGroupItemsEntityInstance().delete(self.id)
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
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.groups.BasicGroupItemsEntityFactory import BasicGroupItemsEntityFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Update Pricing Successful"
            values = self.getHashMap()
            BasicGroupItemsEntityFactory.getInstance().getBasicGroupItemsEntityInstance().update(values)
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
# from org.allbinary.business.user.commerce.inventory.item.group.BasicGroupItemData import BasicGroupItemData
# from org.allbinary.data.tables.user.commerce.inventory.item.groups.BasicGroupItemsEntityFactory import BasicGroupItemsEntityFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


