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
# package org.allbinary.business.installer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.business.installer.InitDb import InitDb


#Warning you must have sql root access
@java_inherited_overloads
class DynamicInitDb(InitDb):

    def __init__(self, *args):
        if len(args) == 1:
            DynamicInitDb._constructor1(self, *args)
        elif len(args) == 2:
            DynamicInitDb._constructor2(self, *args)
    

    def _constructor1(self, abeClientInformation):
        from ab.org.allbinary.business.init.db.InitDbHelperFactory import InitDbHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        super(DynamicInitDb, self).__init__()
        self.setHelper(InitDbHelperFactory.getInstance(abeClientInformation))
    

    def _constructor2(self, abeClientInformation, databaseConnectionInfoInterface):
        from ab.org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface
        from ab.org.allbinary.business.init.db.InitDbHelperFactory import InitDbHelperFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        super(DynamicInitDb, self).__init__()
        self.setHelper(InitDbHelperFactory.getInstance(abeClientInformation, databaseConnectionInfoInterface))
# from org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface
# from org.allbinary.business.init.db.InitDbHelperFactory import InitDbHelperFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException


