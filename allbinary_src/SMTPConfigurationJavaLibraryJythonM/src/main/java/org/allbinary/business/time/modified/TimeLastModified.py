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
# package org.allbinary.business.time.modified

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.business.time.Time import Time


@java_inherited_overloads
class TimeLastModified(Time):

    def __init__(self, *args):
        if len(args) == 1:
            TimeLastModified.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)):
            TimeLastModified._constructor1_1(self, *args)
        else:
            TimeLastModified._constructor1_2(self, *args)
    

    def _constructor1_1(self, time):
        super(TimeLastModified, self).__init__(int(time))
    

    def _constructor1_2(self, time):
        super(TimeLastModified, self).__init__(time)


