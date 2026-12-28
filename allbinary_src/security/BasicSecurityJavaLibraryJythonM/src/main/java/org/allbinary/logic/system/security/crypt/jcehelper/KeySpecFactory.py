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
from ab.java.lang.JavaRuntimeStatic import java_mixed_overload

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class KeySpecFactory(object):
    instance = None

    def _init_fields(self):
        self.DES = "DES"
        self.DESEDE = "DESede"
        self.BLOWFISH = "Blowfish"
    

    @staticmethod
    def getInstance_j0():
        return KeySpecFactory.instance
    

    def __init__(self):
        KeySpecFactory._init_fields(self)
    

    @java_hints(algorithm="str", keyData="list[int]")
    def getInstance_j2(self, algorithm, keyData):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            tsUtil = TsUtil.getInstance()
            if ((algorithm > self.DES) - (algorithm < self.DES)) == 0:
                return DESKeySpec(keyData)
            elif ((algorithm > self.DESEDE) - (algorithm < self.DESEDE)) == 0:
                return DESedeKeySpec(keyData)
            else:
                raise RuntimeError()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
            raise RuntimeError()

    @java_mixed_overload
    def getInstance(self=None, *args):
        if self is None and not args: return KeySpecFactory.getInstance_j0()
        implementation = KeySpecFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, KeySpecFactory)(*args)
        return super(KeySpecFactory, self).getInstance(*args)
# from java.security.spec.KeySpec import KeySpec
# from javax.crypto.spec.DESKeySpec import DESKeySpec
# from javax.crypto.spec.DESedeKeySpec import DESedeKeySpec
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _KeySpecFactory_instance():
    return KeySpecFactory()

lazy_static(KeySpecFactory, "instance", _KeySpecFactory_instance)

