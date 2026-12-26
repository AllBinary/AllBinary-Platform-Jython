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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.org.allbinary.data.generator.IdGeneratorInterface import IdGeneratorInterface


class UniqueIdGenerator(IdGeneratorInterface):
    EXT = ".unq"
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "newFile" not in vars(self): self.newFile = None
        self.id = 0
    

    def __init__(self):
        UniqueIdGenerator._init_fields(self)
    

    @java_hints(value="int")
    def initialize(self, value):
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.newFile.createNewFile()
            idData = DataOutputStreamFactory.getInstance().getInstanceForAbFile(self.newFile)
            idData.writeLong(value)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().IDLOGGING):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, "initialize", e)
    

    # throws Exception
    @java_hints(filePathName="str", name="str")
    def setFile(self, filePathName, name):
        with self._lock:
            return UniqueIdGenerator.__dict__["_setFile_unlocked"].__get__(self, UniqueIdGenerator)(filePathName, name)

    @java_hints(filePathName="str", name="str")
    def _setFile_unlocked(self, filePathName, name):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        self.newFile = AbFile.createAbFile(filePathName)
    

    # throws IOException
    def getNext(self):
        with self._lock:
            return UniqueIdGenerator.__dict__["_getNext_unlocked"].__get__(self, UniqueIdGenerator)()

    def _getNext_unlocked(self):
        from ab.org.allbinary.logic.io.AbDataInputStream import AbDataInputStream
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        idData = None
        idOutData = None
        try:
            idFile = AbFileInputStream.createFromAbFile(self.newFile)
            idData = AbDataInputStream(idFile)
            self.id = idData.readLong()
            idOutFile = AbFileOutputStream.createFromAbFile(self.newFile)
            idOutData = AbDataOutputStream(idOutFile)
            idOutData.writeLong((_jw if [_jw for _jw in (self.id + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000))
            idLong = int(self.id)
            return unicode(idLong)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().IDLOGGING):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, "getNext", e)
            return "Error"
        finally:
            StreamUtil.getInstance().close(idData)
            StreamUtil.getInstance().close(idOutData)
# from java.io.IOException import IOException
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.AbDataInputStream import AbDataInputStream
# from org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
# from org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
# from org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
# from org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


