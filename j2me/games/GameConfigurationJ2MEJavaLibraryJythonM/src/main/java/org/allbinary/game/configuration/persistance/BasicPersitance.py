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
# package org.allbinary.game.configuration.persistance

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class BasicPersitance(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.persistance.PlatformRecordIdUtil import PlatformRecordIdUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.persistanceStrings = PersistanceStrings.getInstance()
        self.platformRecordIdUtil = PlatformRecordIdUtil.getInstance()
        if "recordId" not in vars(self): self.recordId = None
        self.valueList = BasicArrayListD()
        self.idList = BasicArrayListD()
    

    @java_hints(recordId="str")
    def __init__(self, recordId):
        BasicPersitance._init_fields(self)
        self.recordId = recordId
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def deleteRecoreStore(self, abeClientInformation):
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        RecordStore.deleteRecordStore(self.getRecordId(abeClientInformation))
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def deleteAll(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        size = self.idList.size()
        for index in range(0, size):
            integer = self.idList.objectArray[index]
            self.delete(abeClientInformation, int(integer))
        self.clear()
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", deleteId="int")
    def delete(self, abeClientInformation, deleteId):
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        recordStore = NullRecordStore.NULL_RECORD_STORE
        try:
            self.logUtil.putF(unicode(StringMaker().append(self.persistanceStrings.DELETING_WITH_ID).appendint(deleteId)), self, self.commonStrings.delete)
            recordStore = RecordStore.openRecordStore(self.getRecordId(abeClientInformation), True)
            recordStore.deleteRecord(deleteId)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            raise e
        finally:
            if recordStore is not None:
                PreLogUtil.put(self.persistanceStrings.CLOSING_RECORDSTORE, self, self.commonStrings.delete)
                recordStore.closeRecordStore()
    

    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def getRecordId(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        return self.platformRecordIdUtil.getRecordId(abeClientInformation, self.recordId)
    

    def getList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.valueList
    

    def getIds(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.idList
    

    def clear(self):
        self.valueList.clear()
        self.idList.clear()
# from javax.microedition.rms.RecordStore import RecordStore
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.persistance.PlatformRecordIdUtil import PlatformRecordIdUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
from ab.org.allbinary.game.configuration.persistance.PersistanceStrings import PersistanceStrings


