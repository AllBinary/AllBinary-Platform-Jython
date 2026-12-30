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
# package org.allbinary.logic.system.security.crypt.jcehelper

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.init.crypt.jcehelper.CryptInterface import CryptInterface


class BasicCrypt(CryptInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.java.byteutil.ByteUtil import ByteUtil
        self.byteUtil = ByteUtil.getInstance()
        if "key" not in vars(self): self.key = None
    

    @java_hints(keyAsString="str")
    def __init__(self, keyAsString):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        BasicCrypt._init_fields(self)
        key = NullUtil.getInstance().NULL_BYTE_ARRAY
        try:
            key = TsUtil.getInstance().getByteArray(keyAsString)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE(commonStrings.EXCEPTION, self, "AbCrypt(alg,key)", e)
        self.key = key
    

    @java_hints(array="list[int]")
    def encrypt(self, array):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            return self.mutilate(array)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE("Encrypt Failed", self, "encrypt", e)
            return NullUtil.getInstance().NULL_BYTE_ARRAY
    

    @java_hints(array="list[int]")
    def decrypt(self, array):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            return self.mutilate(array)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE("decrypt Failed", self, "decrypt", e)
            return NullUtil.getInstance().NULL_BYTE_ARRAY
    

    @java_hints(array="list[int]")
    def mutilate(self, array):
        value = 0
        for index in range(0, len(self.key)):
            value = self.key[index]
            array = self.byteUtil.xor(array, value)
        return array
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.java.byteutil.ByteUtil import ByteUtil
# from org.allbinary.string.CommonStrings import CommonStrings


