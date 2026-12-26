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


@java_inherited_overloads
class LicensingException(Exception):
    serialVersionUID = 1

    def __init__(self, *args):
        if len(args) == 0:
            LicensingException._constructor0(self, *args)
        elif len(args) == 1:
            LicensingException._constructor1(self, *args)
    

    def _constructor0(self):
        super(LicensingException, self).__init__()
    

    @java_hints(msg="str")
    def _constructor1(self, msg):
        super(LicensingException, self).__init__(msg)


