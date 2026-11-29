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
# package org.allbinary.init.crypt.jcehelper

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicCryptUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tsUtil = TsUtil.getInstance()
        self.XML_START = "<?xml"

    def __init__(self):
        BasicCryptUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BasicCryptUtil.instance
    

    # throws Exception
    def getDecryptedInputStream(self, inputStream, cryptInterface):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.InputStream import InputStream
        buffer = ByteArrayOutputStream()
        ch = 0
        while True:
            ch = inputStream.read()
            if ch == -1:
                break
            buffer.write(ch)
        decrypted = cryptInterface.decrypt(buffer.toByteArray())
        decryptedString = bytes(decrypted).decode()
        index = decryptedString.find(self.XML_START)
        if index > 0:
            decryptedString = decryptedString[index:]
        return ByteArrayInputStream(self.tsUtil.getByteArray(decryptedString))
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.InputStream import InputStream
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _BasicCryptUtil_instance():
    return BasicCryptUtil()

lazy_static(BasicCryptUtil, "instance", _BasicCryptUtil_instance)

