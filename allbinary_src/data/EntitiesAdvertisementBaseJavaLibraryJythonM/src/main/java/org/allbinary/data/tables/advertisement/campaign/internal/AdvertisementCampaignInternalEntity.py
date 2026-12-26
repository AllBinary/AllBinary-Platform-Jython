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
# package org.allbinary.data.tables.advertisement.campaign.internal

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.sql.AbSqlBean import AbSqlBean
from ab.org.allbinary.data.tables.advertisement.campaign.internal.AdvertisementCampaignInternalEntityInterface import AdvertisementCampaignInternalEntityInterface


@java_inherited_overloads
class AdvertisementCampaignInternalEntity(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbSqlBean, AdvertisementCampaignInternalEntityInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("tableName", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tableName = "adCampaignInternal"
    

    def __init__(self):
        AdvertisementCampaignInternalEntity._java_defaults(self)
        from ab.org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
        super(AdvertisementCampaignInternalEntity, self).__init__(UserDbInitInfo())
        AdvertisementCampaignInternalEntity._init_fields(self)
        self.setTableName(self.tableName)
    

    @java_hints(value="str")
    def delete(self, value):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            java_super_call(super(AdvertisementCampaignInternalEntity, self), "deleteWhere", StoreFrontData.getInstance().NAME, value)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.putF(self.commonStrings.SUCCESS, self, self.commonStrings.delete)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.delete, e)
    

    @java_hints(storeName="str")
    def getCampaignsInStore(self, storeName):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaign import AdvertisementCampaign
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaignInterface import AdvertisementCampaignInterface
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaigns import AdvertisementCampaigns
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaignsInterface import AdvertisementCampaignsInterface
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        keysAndValues = StdUtil.getInstance().createHashMap()
        keysAndValues.put(StoreFrontData.getInstance().NAME, storeName)
        hashMapVector = java_super_call(super(AdvertisementCampaignInternalEntity, self), "getRows", keysAndValues)
        vector = BasicArrayListD()
        size = hashMapVector.size()
        for index in range(0, size):
            hashMap = hashMapVector.get(index)
            if hashMap is not None:
                vector.add(AdvertisementCampaign(hashMap))
        return AdvertisementCampaigns(vector)
    

    @java_hints(storeName="str", name="str")
    def get(self, storeName, name):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaign import AdvertisementCampaign
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaignData import AdvertisementCampaignData
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaignInterface import AdvertisementCampaignInterface
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        keysAndValues = StdUtil.getInstance().createHashMap()
        keysAndValues.put(StoreFrontData.getInstance().NAME, storeName)
        keysAndValues.put(AdvertisementCampaignData.getInstance().NAME, name)
        hashMap = java_super_call(super(AdvertisementCampaignInternalEntity, self), "getRow", keysAndValues)
        if hashMap is not None:
            return AdvertisementCampaign(hashMap)
        else:
            return None
    

    @java_hints(updatedValues="HashMap")
    def update(self, updatedValues):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        java_super_call(super(AdvertisementCampaignInternalEntity, self), "updateWhere", EntryData.getInstance().getInstance().ID, updatedValues.get(EntryData.getInstance().getInstance().ID), updatedValues)
    

    def createTableStatement(self):
        from ab.org.allbinary.business.advertisement.campaign.AdvertisementCampaignData import AdvertisementCampaignData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.time.TimeData import TimeData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        entryData = EntryData.getInstance().getInstance()
        advertisementCampaignData = AdvertisementCampaignData.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(self.sqlStrings.CREATE_TABLE)
        stringBuffer.append(self.getTableName())
        stringBuffer.append(self.sqlStrings.START)
        stringBuffer.append(entryData.ID).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(StoreFrontData.getInstance().NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(advertisementCampaignData.NAME).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(advertisementCampaignData.DESCRIPTION).append(self.sqlTypeStrings.MAX_CHAR_COLUMN_NOT_NULL).append(advertisementCampaignData.CONFIG).append(self.sqlTypeStrings.BLOB_NOT_NULL).append(TimeData.getInstance().START).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(TimeData.getInstance().END).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(entryData.TIMECREATED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(entryData.LASTMODIFIED).append(self.sqlTypeStrings.MAX_BIG_INT_UNSIGNED_NOT_NULL).append(self.sqlStrings.PRIMARY_KEY).append(entryData.ID).append(self.sqlStrings.END)
        return unicode(stringBuffer)
    

    def createTable(self):
        returnStr = java_super_call(super(AdvertisementCampaignInternalEntity, self), "createTable", self.createTableStatement())
        return returnStr
    

    def dropTable(self):
        return java_super_call(super(AdvertisementCampaignInternalEntity, self), "dropTable")
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        java_super_call(super(AdvertisementCampaignInternalEntity, self), "insert", values)
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.advertisement.campaign.AdvertisementCampaign import AdvertisementCampaign
# from org.allbinary.business.advertisement.campaign.AdvertisementCampaignData import AdvertisementCampaignData
# from org.allbinary.business.advertisement.campaign.AdvertisementCampaignInterface import AdvertisementCampaignInterface
# from org.allbinary.business.advertisement.campaign.AdvertisementCampaigns import AdvertisementCampaigns
# from org.allbinary.business.advertisement.campaign.AdvertisementCampaignsInterface import AdvertisementCampaignsInterface
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.init.db.UserDbInitInfo import UserDbInitInfo
# from org.allbinary.business.time.TimeData import TimeData
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


