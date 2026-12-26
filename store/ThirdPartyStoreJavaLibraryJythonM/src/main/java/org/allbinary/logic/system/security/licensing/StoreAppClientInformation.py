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
# package org.allbinary.logic.system.security.licensing

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.thirdparty.store.LongArrayIdentifierInterface import LongArrayIdentifierInterface
from ab.org.allbinary.logic.system.security.licensing.AbeClientInformation import AbeClientInformation


@java_inherited_overloads
class StoreAppClientInformation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbeClientInformation, LongArrayIdentifierInterface))
    def _java_defaults(self):
        vars(self).setdefault("longArrayIdentifier", None)

    def _init_fields(self):
        if "longArrayIdentifier" not in vars(self): self.longArrayIdentifier = None
    

    @java_hints(name="str", version="str", specialName="str", shortName="str", longArrayIdentifier="list[int]")
    def __init__(self, name, version, specialName, shortName, longArrayIdentifier):
        StoreAppClientInformation._java_defaults(self)
        super(StoreAppClientInformation, self).__init__(name, version, specialName, shortName)
        StoreAppClientInformation._init_fields(self)
        self.longArrayIdentifier = longArrayIdentifier
    

    def getLongArrayIdentifier(self):
        return self.longArrayIdentifier


