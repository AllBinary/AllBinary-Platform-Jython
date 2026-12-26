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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.init.crypt.jcehelper.CryptInterface import CryptInterface


class AbBasicCrypt(CryptInterface):

    def _init_fields(self):
        if "cipher" not in vars(self): self.cipher = None
        if "secretKey" not in vars(self): self.secretKey = None
        if "algorithm" not in vars(self): self.algorithm = None
        if "key" not in vars(self): self.key = None
    

    @java_hints(algorithm="str", key="str")
    def __init__(self, algorithm, key):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        AbBasicCrypt._init_fields(self)
        try:
            self.algorithm = algorithm
            self.key = java_get_bytes(key)
            self.init()
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE(commonStrings.EXCEPTION, self, "AbCrypt(alg,key)", e)
    

    def init(self):
        from ab.org.allbinary.logic.system.security.crypt.jcehelper.KeySpecFactory import KeySpecFactory
        from ab.java.security.Provider import Provider
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.com.sun.crypto.provider.SunJCE import SunJCE
        try:
            sunJce = SunJCE()
            Security.addProvider(sunJce)
            keySpec = KeySpecFactory.getInstance().getInstance(self.algorithm, self.key)
            keyFactory = SecretKeyFactory.getInstance(self.algorithm)
            self.secretKey = keyFactory.generateSecret(keySpec)
            self.cipher = Cipher.getInstance(self.algorithm)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE("init Failed", self, commonStrings.INIT, e)
    

    @java_hints(array="list[int]")
    def encrypt(self, array):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            self.cipher.init(Cipher.ENCRYPT_MODE, self.secretKey)
            ivArray = self.secretKey.getEncoded()
            encrypted = self.cipher.doFinal(array)
            result = [0] * (((((len(ivArray) + len(encrypted)) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            PreLogUtil.put("ivArray Length: " + unicode(len(ivArray)), self, "encrypt")
            for index in range(0, len(ivArray)):
                result[index] = ivArray[index]
            for index in range(0, len(encrypted)):
                result[index + len(ivArray)] = encrypted[index]
            return result
        except Exception as e:
            PreLogUtil.putOE("Encrypt Failed", self, "encrypt", e)
            return None
    

    @java_hints(array="list[int]")
    def decrypt(self, array):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            self.cipher.init(Cipher.DECRYPT_MODE, self.secretKey)
            ivArray = [0] * (8)
            for index in range(0, 8):
                ivArray[index] = array[index]
            PreLogUtil.put("ivArray Length: " + unicode(len(ivArray)), self, "encrypt")
            result = [0] * (((((len(array) - len(ivArray)) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            for index in range(len(ivArray), len(array)):
                result[index - len(ivArray)] = array[index]
            decrypted = self.cipher.doFinal(result)
            return result
        except Exception as e:
            PreLogUtil.putOE("decrypt Failed", self, "decrypt", e)
            return None
# from java.security.Provider import Provider
# from java.security.Security import Security
# from java.security.spec.KeySpec import KeySpec
# from javax.crypto.Cipher import Cipher
# from javax.crypto.SecretKey import SecretKey
# from javax.crypto.SecretKeyFactory import SecretKeyFactory
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from com.sun.crypto.provider.SunJCE import SunJCE


