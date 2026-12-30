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


class AbCrypt(CryptInterface):

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        self.tsUtil = TsUtil.getInstance()
        self.secretComposite = BaseSecretComposite.NULL_SECRET_COMPOSITE
        if "algorithm" not in vars(self): self.algorithm = None
    

    @java_hints(algorithm="str")
    def __init__(self, algorithm):
        AbCrypt._init_fields(self)
        self.algorithm = algorithm
    

    @java_hints(keyAsString="str")
    def init(self, keyAsString):
        from ab.org.allbinary.logic.system.security.crypt.jcehelper.KeySpecFactory import KeySpecFactory
        from ab.org.allbinary.logic.system.security.crypt.jcehelper.SecretComposite import SecretComposite
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.bouncycastle.jce.provider.BouncyCastleProvider import BouncyCastleProvider
        commonStrings = CommonStrings.getInstance()
        try:
            try:
                Security.addProvider(BouncyCastleProvider())
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                PreLogUtil.putOE(commonStrings.EXCEPTION, self, commonStrings.INIT, e)
            key = self.tsUtil.getByteArray(keyAsString)
            keySpec = KeySpecFactory.getInstance().getInstance(self.algorithm, key)
            keyFactory = SecretKeyFactory.getInstance(self.algorithm)
            secretKey = keyFactory.generateSecret(keySpec)
            cipher = Cipher.getInstance(self.algorithm)
            self.secretComposite = SecretComposite(secretKey, cipher, key)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE("init Failed", self, commonStrings.INIT, e)
    

    @java_hints(array="list[int]")
    def encrypt(self, array):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            return self.secretComposite.encrypt(array)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE("Encrypt Failed", self, "encrypt", e)
            return NullUtil.getInstance().NULL_BYTE_ARRAY
    

    @java_hints(array="list[int]")
    def decrypt(self, array):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            return self.secretComposite.decrypt(array)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE("decrypt Failed", self, "decrypt", e)
            return NullUtil.getInstance().NULL_BYTE_ARRAY
# from java.security.Security import Security
# from java.security.spec.KeySpec import KeySpec
# from javax.crypto.Cipher import Cipher
# from javax.crypto.SecretKey import SecretKey
# from javax.crypto.SecretKeyFactory import SecretKeyFactory
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.bouncycastle.jce.provider.BouncyCastleProvider import BouncyCastleProvider
from ab.org.allbinary.logic.system.security.crypt.jcehelper.BaseSecretComposite import BaseSecretComposite


