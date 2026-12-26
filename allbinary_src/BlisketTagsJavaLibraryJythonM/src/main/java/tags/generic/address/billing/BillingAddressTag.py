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
# package tags.generic.address.billing

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.tags.StoreValidationTransformTag import StoreValidationTransformTag


@java_inherited_overloads
class BillingAddressTag(StoreValidationTransformTag):
    

    def __init__(self):
        super(BillingAddressTag, self).__init__()
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.business.user.address.BillingAddressData import BillingAddressData
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        try:
            if self.getCommand() is not None:
                if java_compare_to(self.getCommand(), GLOBALS2.VIEW) == 0:
                    self.setName("Basic Billing Address View")
                    self.setObjectFile("views.generic.address.billing.ValidationView")
                elif java_compare_to(self.getCommand(), GLOBALS2.EDIT) == 0:
                    self.setName("Basic Billing Address View")
                    self.setObjectFile("views.generic.address.billing.EditValidationView")
                elif java_compare_to(self.getCommand(), GLOBALS2.NEW) == 0:
                    self.setName("Basic Billing Address View")
                    self.setObjectFile("views.generic.address.billing.NewValidationView")
                elif java_compare_to(self.getCommand(), self.commonStrings.INSERT) == 0:
                    self.setName("Basic Billing Address View")
                    self.setObjectFile("views.generic.address.billing.AddValidationView")
                elif java_compare_to(self.getCommand(), self.commonStrings.DELETE) == 0:
                    self.setName("Basic Billing Address View")
                    self.setObjectFile("views.generic.address.billing.DeleteValidationView")
                elif java_compare_to(self.getCommand(), BillingAddressData.SELECT) == 0:
                    self.setName("Basic Billing Address View")
                    self.setObjectFile("views.generic.address.billing.SelectValidationView")
                elif java_compare_to(self.getCommand(), BillingAddressData.SETTOSHIPPINGADDRESS) == 0:
                    self.setName("Basic Billing Address View")
                    self.setObjectFile("views.generic.address.billing.SetValidationView")
                else:
                    raise Exception("No Such View Command: " + (_js if [_js for _js in (self.getCommand(),)][0] is not None else "null"))
                return java_super_call(super(BillingAddressTag, self), "doStartTag")
            raise Exception("Command Null")
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from javax.servlet.jsp.JspTagException import JspTagException
# from org.allbinary.business.user.address.BillingAddressData import BillingAddressData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.globals.GLOBALS2 import GLOBALS2


