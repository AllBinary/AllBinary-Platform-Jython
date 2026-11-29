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
# package org.allbinary.business.init.db

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.business.init.db.DbInitInfo import DbInitInfo


@java_inherited_overloads
class StaticPagesDbInitInfo(DbInitInfo):
    INITFILE = "staticpagesbinitdata.dat"

    def __init__(self, *args):
        if len(args) == 0:
            StaticPagesDbInitInfo._constructor0(self, *args)
        elif len(args) == 1:
            StaticPagesDbInitInfo._constructor1(self, *args)
    

    def _constructor0(self):
        super(StaticPagesDbInitInfo, self).__init__(StaticPagesDbInitInfo.INITFILE, True)
    

    def _constructor1(self, read):
        super(StaticPagesDbInitInfo, self).__init__(StaticPagesDbInitInfo.INITFILE, read)


