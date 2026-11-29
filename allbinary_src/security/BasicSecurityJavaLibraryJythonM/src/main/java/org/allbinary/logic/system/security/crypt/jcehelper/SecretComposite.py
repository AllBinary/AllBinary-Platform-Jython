# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.system.security.crypt.jcehelper.BaseSecretComposite import BaseSecretComposite


@java_inherited_overloads
class SecretComposite(BaseSecretComposite):
    def _java_defaults(self):
        vars(self).setdefault("byteUtil", None)
        vars(self).setdefault("cipher", None)
        vars(self).setdefault("secretKey", None)
        vars(self).setdefault("key", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.java.byteutil.ByteUtil import ByteUtil
        self.byteUtil = ByteUtil.getInstance()
        if "cipher" not in vars(self): self.cipher = None
        if "secretKey" not in vars(self): self.secretKey = None
        if "key" not in vars(self): self.key = None
    

    def __init__(self, secretKey, cipher, key):
        SecretComposite._java_defaults(self)
        super(SecretComposite, self).__init__()
        SecretComposite._init_fields(self)
        self.secretKey = secretKey
        self.cipher = cipher
        self.key = key
    

    # throws Exception
    def encrypt(self, array):
        array = self.mutilate(array)
        self.cipher.init(Cipher.ENCRYPT_MODE, self.secretKey)
        return self.cipher.doFinal(array)
    

    # throws Exception
    def decrypt(self, array):
        self.cipher.init(Cipher.DECRYPT_MODE, self.secretKey)
        return self.mutilate(self.cipher.doFinal(array))
    

    def mutilate(self, array):
        for index in range(0, len(self.key)):
            value = self.key[index]
            if value < 8 and value > 0:
                array = self.byteUtil.xorByte(array, value)
        return array
# from javax.crypto.Cipher import Cipher
# from javax.crypto.SecretKey import SecretKey
# from org.allbinary.logic.java.byteutil.ByteUtil import ByteUtil


