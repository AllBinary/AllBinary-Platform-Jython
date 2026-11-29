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
# package org.allbinary.logic.system.security

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AbCryptUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        self.streamUtil = StreamUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return AbCryptUtil.instance
    

    def __init__(self):
        AbCryptUtil._init_fields(self)
    

    # throws Exception
    def decrypt(self, inputStream, key):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.system.security.crypt.jcehelper.AbCrypt import AbCrypt
        from ab.org.allbinary.logic.system.security.crypt.jcehelper.KeySpecFactory import KeySpecFactory
        outputStream = None
        try:
            outputStream = self.streamUtil.get(inputStream, ByteArrayOutputStream(), [0] * (16384))
            abCrypt = AbCrypt(KeySpecFactory.getInstance().DESEDE)
            abCrypt.init(key)
            return abCrypt.decrypt(outputStream.toByteArray())
        finally:
            self.streamUtil.close(outputStream)
            self.streamUtil.close(inputStream)
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.InputStream import InputStream
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.system.security.crypt.jcehelper.AbCrypt import AbCrypt
# from org.allbinary.logic.system.security.crypt.jcehelper.KeySpecFactory import KeySpecFactory


def _AbCryptUtil_instance():
    return AbCryptUtil()

lazy_static(AbCryptUtil, "instance", _AbCryptUtil_instance)

