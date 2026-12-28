from HiggsAnalysis.CombinedLimit.PhysicsModel import *
import ROOT, os


class bbbarAsym(PhysicsModel):
    "assume the SM coupling but let the Higgs mass to float"
    def __init__(self):
        PhysicsModel.__init__(self)
        self.dict_xmap={
            'blogx_-InfTo-4.5':'_b_Under_m4.5',
            'blogx_-4.5To-3.5':'_b_m4.5_To_m3.5',
            'blogx_-3.5To0':'_b_Over_m3.5',

            'bbarlogx_-InfTo-4.5':'_bbar_Under_m4.5',
            'bbarlogx_-4.5To-3.5':'_bbar_m4.5_To_m3.5',
            'bbarlogx_-3.5To0':'_bbar_Over_m3.5',            
            
        }


    def doParametersOfInterest(self):
        print("<doParametersOfInterest>")
        """Create POI out of signal strength """

        POI_LIST=[]
        ###----
        LIST_XSUFFIX=['Under_m4.5','m4.5_To_m3.5','Over_m3.5']
        
        for SUFFIX in LIST_XSUFFIX:
        
            self.modelBuilder.doVar(f"bPDFasym_{SUFFIX}[0,-1,1]")

            self.modelBuilder.doVar(f"C_{SUFFIX}[1,0.1,2]")


            POI_LIST.append(f'bPDFasym_{SUFFIX}')



            self.modelBuilder.factory_( f'expr::r_bbar_{SUFFIX}(\"@0*(1+@1)\", C_{SUFFIX},bPDFasym_{SUFFIX})')
            self.modelBuilder.factory_( f'expr::r_b_{SUFFIX}(\"@0*(1-@1)\", C_{SUFFIX},bPDFasym_{SUFFIX})')

        for S1 in LIST_XSUFFIX:
            for S2 in LIST_XSUFFIX:
                self.modelBuilder.factory_(
                    f'expr::r_b_{S1}_bbar_{S2}("@0*@1", r_b_{S1}, r_bbar_{S2})'
                )

                if S1 == S2:
                    self.modelBuilder.factory_(
                        f'expr::r_b_{S1}_b_{S2}("@0*@0", r_b_{S1})'
                    )
                    self.modelBuilder.factory_(
                        f'expr::r_bbar_{S1}_bbar_{S2}("@0*@0", r_bbar_{S1})'
                    )
                else:
                    self.modelBuilder.factory_(
                        f'expr::r_b_{S1}_b_{S2}("@0*@1", r_b_{S1}, r_b_{S2})'
                    )
                    self.modelBuilder.factory_(
                        f'expr::r_bbar_{S1}_bbar_{S2}("@0*@1", r_bbar_{S1}, r_bbar_{S2})'
                    )

        

        POIS=",".join(POI_LIST)
        print(POIS)
        self.modelBuilder.doSet("POI",POIS)


    def setPhysicsOptions(self,physOptions):
        print("<setPhysicsOptions>")
        print(str(physOptions))

        self.opt1=False
        for po in physOptions:
            if po=="someoption":
                self.opt1=True
        
    def getYieldScale(self,bin,process): ##bin process in datacard
        scale='r'
        dict_x_count=[
            'blogx_-3.5To0',
            'blogx_-4.5To-3.5',
            'blogx_-InfTo-4.5',

            'bbarlogx_-3.5To0',
            'bbarlogx_-4.5To-3.5',
            'bbarlogx_-InfTo-4.5',
        ]
        for xregion in dict_x_count:
            this_n=process.count(xregion)
            if this_n==1:
                scale+=self.dict_xmap[xregion]
            elif this_n==2:
                scale=scale+ self.dict_xmap[xregion]+self.dict_xmap[xregion]

        if scale=='r':
            scale=1
        print(process,scale)
        return scale
bbbarAsymFit=bbbarAsym()
