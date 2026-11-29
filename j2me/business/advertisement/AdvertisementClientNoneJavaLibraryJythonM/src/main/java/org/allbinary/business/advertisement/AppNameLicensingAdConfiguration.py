# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.business.advertisement

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.business.advertisement.AdConfiguration import AdConfiguration


@java_inherited_overloads
class AppNameLicensingAdConfiguration(AdConfiguration):
    

    def __init__(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(AppNameLicensingAdConfiguration, self).__init__([StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING])
# from org.allbinary.logic.string.StringUtil import StringUtil


