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
# package org.allbinary.data.generator

from __future__ import absolute_import, division, print_function, unicode_literals

import threading
from ab.org.allbinary.data.generator.IdGeneratorInterface import IdGeneratorInterface


class UniqueIdGenerator(IdGeneratorInterface):
    EXT = ".unq"
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "idGeneratorEntity" not in vars(self): self.idGeneratorEntity = None
        if "name" not in vars(self): self.name = None
    

    def __init__(self):
        from ab.org.allbinary.data.tables.generator.IdGeneratorEntity import IdGeneratorEntity
        from ab.org.allbinary.data.tables.generator.IdGeneratorEntityFactory import IdGeneratorEntityFactory
        UniqueIdGenerator._init_fields(self)
        self.idGeneratorEntity = IdGeneratorEntityFactory.getInstance()
    

    def initialize(self, value):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            vector = BasicArrayListD()
            vector.add(self.name)
            vector.add(unicode(unicode(value)))
            self.idGeneratorEntity.insert(vector)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().IDLOGGING):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, "initialize", e)
    

    # throws Exception
    def setFile(self, filePathName, name):
        with self._lock:
            return UniqueIdGenerator.__dict__["_setFile_unlocked"].__get__(self, UniqueIdGenerator)(filePathName, name)

    def _setFile_unlocked(self, filePathName, name):
        self.name = name
    

    # throws IOException
    def getNext(self):
        with self._lock:
            return UniqueIdGenerator.__dict__["_getNext_unlocked"].__get__(self, UniqueIdGenerator)()

    def _getNext_unlocked(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            idLong = self.idGeneratorEntity.get(self.name)
            newValue = unicode(int(idLong) + 1)
            self.idGeneratorEntity.update(self.name, newValue)
            return unicode(idLong)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().IDLOGGING):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, "getNext", e)
            return "Error"
# from java.io.IOException import IOException
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tables.generator.IdGeneratorEntity import IdGeneratorEntity
# from org.allbinary.data.tables.generator.IdGeneratorEntityFactory import IdGeneratorEntityFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


