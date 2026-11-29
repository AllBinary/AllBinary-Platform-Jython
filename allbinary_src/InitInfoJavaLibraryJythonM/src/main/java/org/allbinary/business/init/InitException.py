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
# package org.allbinary.business.init

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads


@java_inherited_overloads
class InitException(Exception):

    def __init__(self, *args):
        if len(args) == 0:
            InitException._constructor0(self, *args)
        elif len(args) == 1:
            InitException._constructor1(self, *args)
    

    def _constructor0(self):
        super(InitException, self).__init__()
    

    def _constructor1(self, msg):
        super(InitException, self).__init__(msg)


