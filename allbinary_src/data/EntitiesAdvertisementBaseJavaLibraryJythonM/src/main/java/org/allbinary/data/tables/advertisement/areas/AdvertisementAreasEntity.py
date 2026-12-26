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
# package org.allbinary.data.tables.advertisement.areas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.advertisement.areas.AdvertisementAreasEntityInterface import AdvertisementAreasEntityInterface


@java_inherited_overloads
class AdvertisementAreasEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, AdvertisementAreasEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tableName = "advertisements"
    

    def __init__(self):
        AdvertisementAreasEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        super(AdvertisementAreasEntity, self).__init__(UserDbInitInfo())
        AdvertisementAreasEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    @java_hints(value="str")
    def delete(self, value):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(AdvertisementAreasEntity, self), "deleteWhere", EntryData.getInstance().ID, value)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.commonStrings.delete)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.delete, e)
    

    # throws Exception
    @java_hints(storeName="str")
    def get_j1(self, storeName):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.advertisement.area.AdvertisementArea import AdvertisementArea
        from ab.org.allbinary.business.advertisement.area.AdvertisementAreaInterface import AdvertisementAreaInterface
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        keysAndValues = StdUtil.getInstance().createHashMap()
        keysAndValues.put(StoreFrontData.getInstance().NAME, storeName)
        hashMapVector = java_super_call(super(AdvertisementAreasEntity, self), "getRows", keysAndValues)
        vector = BasicArrayListD()
        size = hashMapVector.size()
        for index in range(0, size):
            hashMap = hashMapVector.get(index)
            if hashMap is not None:
                vector.add(AdvertisementArea(hashMap))
        return vector
    

    # throws Exception
    @java_hints(storeName="str", advertisementAreaName="str")
    def get_j2(self, storeName, advertisementAreaName):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.advertisement.area.AdvertisementArea import AdvertisementArea
        from ab.org.allbinary.business.advertisement.area.AdvertisementAreaData import AdvertisementAreaData
        from ab.org.allbinary.business.advertisement.area.AdvertisementAreaInterface import AdvertisementAreaInterface
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        keysAndValues = StdUtil.getInstance().createHashMap()
        keysAndValues.put(StoreFrontData.getInstance().NAME, storeName)
        keysAndValues.put(AdvertisementAreaData.getInstance().NAME, advertisementAreaName)
        hashMap = java_super_call(super(AdvertisementAreasEntity, self), "getRow", keysAndValues)
        if hashMap is not None:
            return AdvertisementArea(hashMap)
        else:
            return None

    def get(self, *args):
        implementation = AdvertisementAreasEntity.__dict__.get("get_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AdvertisementAreasEntity)(*args)
        return super(AdvertisementAreasEntity, self).get(*args)
    

    def createTableStatement(self):
        from ab.org.allbinary.business.advertisement.area.AdvertisementAreaData import AdvertisementAreaData
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaignData import AdvertisementCampaignData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        advertisementAreaData = AdvertisementAreaData.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.START)
        stringBuffer.append(advertisementAreaData.NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(StoreFrontData.getInstance().NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(advertisementAreaData.DESCRIPTION).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(advertisementAreaData.CONSTRAINTS).append(self.sqlTypeStrings.BLOB_NOT_NULL).append(AdvertisementCampaignData.getInstance().NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(EntryData.getInstance().TIMECREATED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(EntryData.getInstance().LASTMODIFIED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.sqlStrings.PRIMARY_KEY).append(advertisementAreaData.NAME).append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        returnStr = java_super_call(super(AdvertisementAreasEntity, self), "createTable", self.createTableStatement())
        return returnStr
    

    @java_hints(updatedValues="HashMap")
    def update(self, updatedValues):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.advertisement.area.AdvertisementAreaData import AdvertisementAreaData
        java_super_call(super(AdvertisementAreasEntity, self), "updateWhere", AdvertisementAreaData.getInstance().NAME, updatedValues.get(AdvertisementAreaData.getInstance().NAME), updatedValues)
    

    def dropTable(self):
        return java_super_call(super(AdvertisementAreasEntity, self), "dropTable")
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        java_super_call(super(AdvertisementAreasEntity, self), "insert", values)
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.advertisement.area.AdvertisementArea import AdvertisementArea
# from org.allbinary.business.advertisement.area.AdvertisementAreaData import AdvertisementAreaData
# from org.allbinary.business.advertisement.area.AdvertisementAreaInterface import AdvertisementAreaInterface
# from org.allbinary.business.advertisement.campaign.AdvertisementCampaignData import AdvertisementCampaignData
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


