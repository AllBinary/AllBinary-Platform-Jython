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
# package org.allbinary.logic.system.security.licensing.registration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RegistrationConfiguration(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.registrationCode = "No Registration Code"
        self.NAME = "registrationid"
        self.FILE = "Registration.dat"
    

    def __init__(self):
        from ab.org.allbinary.logic.io.file.FileFactory import FileFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        RegistrationConfiguration._init_fields(self)
        try:
            if FileFactory.getInstance().isFile(self.FILE):
                self.read()
            else:
                self.write()
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR, e)
    

    @staticmethod
    def getInstance():
        return RegistrationConfiguration.SINGLETON
    

    # throws Exception
    def read(self):
        from ab.java.io.DataInputStream import DataInputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        fileInputStreamFactory = FileStreamFactory.getInstance()
        fileInputStream = fileInputStreamFactory.getFileInputStreamInstance(StringUtil.getInstance().EMPTY_STRING, self.FILE)
        dataInputStream = DataInputStream(fileInputStream)
        self.setRegistrationCode(dataInputStream.readUTF())
        PreLogUtil.put(unicode(StringMaker().append("Read Configuration: ").append(unicode(self))), self, "read")
    

    # throws Exception
    def write(self):
        from ab.java.io.OutputStream import OutputStream
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        dataOutputStream = None
        try:
            self.logUtil.putF(unicode(StringMaker().append("Write Configuration: ").append(unicode(self))), self, "write")
            fileInputStreamFactory = FileStreamFactory.getInstance()
            fileOutputStream = fileInputStreamFactory.getFileOutputStreamInstance(StringUtil.getInstance().EMPTY_STRING, self.FILE)
            dataOutputStream = AbDataOutputStream(fileOutputStream)
            dataOutputStream.writeUTF(self.getRegistrationCode())
            dataOutputStream.flush()
        finally:
            StreamUtil.getInstance().close(dataOutputStream)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append("Registration Code: ").append(self.getRegistrationCode()))

    def __str__(self):
        return self.toString()
    

    @java_hints(registrationCode="str")
    def setRegistrationCode(self, registrationCode):
        self.registrationCode = registrationCode
    

    def getRegistrationCode(self):
        return self.registrationCode
# from java.io.DataInputStream import DataInputStream
# from java.io.InputStream import InputStream
# from java.io.OutputStream import OutputStream
# from org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
# from org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.FileFactory import FileFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil


def _RegistrationConfiguration_SINGLETON():
    return RegistrationConfiguration()

lazy_static(RegistrationConfiguration, "SINGLETON", _RegistrationConfiguration_SINGLETON)

