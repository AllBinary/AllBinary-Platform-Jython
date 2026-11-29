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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BaseSecretComposite(object):
    NULL_SECRET_COMPOSITE = None
    

    # throws Exception
    def encrypt(self, array):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return NullUtil.getInstance().NULL_BYTE_ARRAY
    

    # throws Exception
    def decrypt(self, array):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return NullUtil.getInstance().NULL_BYTE_ARRAY
# from org.allbinary.logic.NullUtil import NullUtil


def _BaseSecretComposite_NULL_SECRET_COMPOSITE():
    return BaseSecretComposite()

lazy_static(BaseSecretComposite, "NULL_SECRET_COMPOSITE", _BaseSecretComposite_NULL_SECRET_COMPOSITE)

